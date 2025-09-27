from typing import Dict, List

# Simple in-memory storage (can be replaced with Redis, DB, etc.)
conversation_memory: Dict[str, List[Dict[str, str]]] = {}

def get_memory(session_id: str) -> List[Dict[str, str]]:
    return conversation_memory.get(session_id, [])

def add_message(session_id: str, role: str, content: str):
    if session_id not in conversation_memory:
        conversation_memory[session_id] = []
    conversation_memory[session_id].append({"role": role, "content": content})
