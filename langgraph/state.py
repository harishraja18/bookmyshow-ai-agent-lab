"""
State schema definitions for LangGraph booking assistant.
"""
from typing import Annotated, Sequence, TypedDict, Optional, List, Any

try:
    from langchain_core.messages import BaseMessage
    from langgraph.graph.message import add_messages
except ImportError:
    BaseMessage = Any
    def add_messages(x, y): return x + y

class BookingState(TypedDict):
    """
    State representing the ongoing booking conversation.
    `messages` uses the `add_messages` reducer which automatically appends new messages.
    """
    messages: Annotated[Sequence[BaseMessage], add_messages]
    user_city: Optional[str]
    selected_show_id: Optional[str]
    selected_seats: Optional[List[str]]
    booking_confirmed: Optional[bool]
