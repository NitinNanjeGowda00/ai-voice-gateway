from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from prometheus_client import generate_latest

from app.websocket.routes import router
from app.auth.jwt_handler import create_token
from app.sessions.session_manager import session_manager

app = FastAPI()

app.include_router(router)


@app.get("/")
async def root():

    return {"message": "AI Voice Gateway Running"}


@app.get("/token")
async def generate_token(user_id: str):

    token = create_token(user_id)

    return {"token": token}


@app.get("/sessions")
async def get_sessions():

    return await session_manager.get_all_sessions()


@app.get("/metrics")
async def metrics():

    return PlainTextResponse(generate_latest())
