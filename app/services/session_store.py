import uuid
from typing import Dict, List, Optional
from datetime import datetime

class SessionStore:
    def __init__(self):
        self._sessions: Dict[str, Dict] = {}

    def create_session(self, text_content: str, filename: str) -> str:
        """Creates a new session and returns the session_id."""
        session_id = str(uuid.uuid4())
        self._sessions[session_id] = {
            "text_content": text_content,
            "filename": filename,
            "history": [],
            "created_at": datetime.now()
        }
        return session_id

    def get_session(self, session_id: str) -> Optional[Dict]:
        """Retrieves a session by ID."""
        return self._sessions.get(session_id)

    def update_history(self, session_id: str, role: str, message: str):
        """Updates the chat history for a session."""
        if session_id in self._sessions:
            self._sessions[session_id]["history"].append({"role": role, "content": message})
