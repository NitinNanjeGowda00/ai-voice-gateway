from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import uuid
import time
import asyncio

from app.auth.jwt_handler import verify_token
from app.sessions.session_manager import session_manager
from app.services.redis_service import redis_client

from app.tools.play_audio import play_audio
from app.services.blocking_tasks import blocking_throttle

from app.services.openai_service import stream_openai_response

from app.services.metrics import (
    ACTIVE_CONNECTIONS,
    TOTAL_CONNECTIONS,
    RATE_LIMIT_REJECTIONS,
    MESSAGES_TOTAL,
    PIPELINE_LATENCY,
    TOTAL_COST_USD,
)

from app.config import MAX_CONCURRENT_CALLS
from app.logger import logger

router = APIRouter()


@router.websocket("/ws/talk")
async def websocket_talk(websocket: WebSocket):

    token = websocket.query_params.get("token")

    # AUTH VALIDATION
    if not token:
        await websocket.close(code=4001)
        return

    try:

        payload = verify_token(token)

        user_id = payload["user_id"]

    except Exception:

        await websocket.close(code=4001)

        return

    # REDIS CONCURRENCY CONTROL
    key = f"user:{user_id}:active_calls"

    active_calls = await redis_client.incr(key)

    await redis_client.expire(key, 3600)

    if active_calls > MAX_CONCURRENT_CALLS:

        RATE_LIMIT_REJECTIONS.inc()

        await redis_client.decr(key)

        await websocket.accept()

        await websocket.send_json({"error": "Concurrency limit exceeded"})

        await websocket.close(code=4001)

        return

    # ACCEPT CONNECTION
    await websocket.accept()

    ACTIVE_CONNECTIONS.inc()

    TOTAL_CONNECTIONS.inc()

    # CREATE SESSION
    session_id = str(uuid.uuid4())

    await session_manager.create_session(session_id, websocket, user_id)

    session = await session_manager.get_session(session_id)

    logger.info(f"Session started: {session_id}")

    try:

        while True:

            # RECEIVE MESSAGE
            message = await websocket.receive()

            # HANDLE TEXT
            if "text" in message:

                data = message["text"]

            # HANDLE AUDIO BYTES
            elif "bytes" in message:

                audio_bytes = message["bytes"]

                logger.info(f"Received audio chunk: " f"{len(audio_bytes)} bytes")

                await websocket.send_text("[Audio chunk received]")

                continue

            else:

                continue

            # START LATENCY TIMER
            start_time = time.perf_counter()

            # ASSIGNMENT THROTTLE
            await asyncio.to_thread(blocking_throttle)

            session.messages_count += 1

            # INPUT TOKEN ESTIMATION
            input_tokens = len(data.split()) * 2

            session.llm_input_tokens += input_tokens

            full_response = ""

            # TOOL EXECUTION
            if "play audio" in data.lower():

                await play_audio(websocket, "Simulated audio stream")

            # OPENAI STREAMING
            async for token in stream_openai_response(data):

                full_response += token

                session.tts_characters += len(token)

                await websocket.send_text(token)

            # OUTPUT TOKEN ESTIMATION
            output_tokens = max(1, len(full_response.split()))

            session.llm_output_tokens += output_tokens

            # STREAM END MARKER
            await websocket.send_text("[END]")

            # LATENCY
            latency = time.perf_counter() - start_time

            PIPELINE_LATENCY.observe(latency)

            MESSAGES_TOTAL.inc()

            TOTAL_COST_USD.inc(session.total_cost())

            logger.info(
                f"""
Session={session_id}
Latency={latency:.3f}s
Cost=${session.total_cost()}
Messages={session.messages_count}
"""
            )

    except WebSocketDisconnect:

        logger.info(f"Disconnected: {session_id}")

    except Exception as e:

        logger.error(f"WebSocket Error: {str(e)}")

    finally:

        ACTIVE_CONNECTIONS.dec()

        await session_manager.remove_session(session_id)

        await redis_client.decr(key)

        logger.info(f"Session cleaned: {session_id}")
