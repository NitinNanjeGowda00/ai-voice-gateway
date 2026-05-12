from openai import AsyncOpenAI

from app.config import OPENAI_API_KEY

from app.services.circuit_breaker import circuit_breaker

client = AsyncOpenAI(api_key=OPENAI_API_KEY)


async def stream_openai_response(message: str, chunk_size: int = 20):

    if not circuit_breaker.can_execute():

        yield ("AI provider temporarily unavailable. " "Please try again shortly.")

        return

    try:

        stream = await client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[{"role": "user", "content": message}],
            stream=True,
        )

        buffer = ""

        async for chunk in stream:

            delta = chunk.choices[0].delta.content

            if delta:

                buffer += delta

                if len(buffer) >= chunk_size:

                    yield buffer

                    buffer = ""

        if buffer:
            yield buffer

        circuit_breaker.record_success()

    except Exception:

        circuit_breaker.record_failure()

        yield ("OpenAI service failure occurred. " "Fallback response activated.")
