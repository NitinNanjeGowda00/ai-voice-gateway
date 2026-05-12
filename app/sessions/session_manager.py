from typing import Dict
from fastapi import WebSocket
from datetime import datetime

from app.services.usage_tracker import estimate_cost


class SessionContext:

    def __init__(self, websocket: WebSocket, user_id: str):

        self.websocket = websocket
        self.user_id = user_id

        self.created_at = datetime.utcnow()

        self.messages_count = 0

        self.stt_seconds = 0
        self.llm_input_tokens = 0
        self.llm_output_tokens = 0
        self.tts_characters = 0

    def total_cost(self):

        total_tokens = self.llm_input_tokens + self.llm_output_tokens

        return estimate_cost(self.stt_seconds, total_tokens, self.tts_characters)

    def stats(self):

        return {
            "user_id": self.user_id,
            "messages_count": self.messages_count,
            "stt_seconds": self.stt_seconds,
            "llm_input_tokens": self.llm_input_tokens,
            "llm_output_tokens": self.llm_output_tokens,
            "tts_characters": self.tts_characters,
            "estimated_cost_usd": self.total_cost(),
            "created_at": self.created_at.isoformat(),
        }


class SessionManager:

    def __init__(self):
        self.sessions: Dict[str, SessionContext] = {}

    async def create_session(self, session_id: str, websocket: WebSocket, user_id: str):

        self.sessions[session_id] = SessionContext(websocket, user_id)

    async def remove_session(self, session_id: str):

        if session_id in self.sessions:
            del self.sessions[session_id]

    async def get_session(self, session_id: str):

        return self.sessions.get(session_id)

    async def get_all_sessions(self):

        return {
            session_id: session.stats() for session_id, session in self.sessions.items()
        }


session_manager = SessionManager()
