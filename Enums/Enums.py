from enum import Enum

class LLMMessageRole(Enum):
    """Standard roles for LLM chat messages."""
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"