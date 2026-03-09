"""
Agent State Schema

Defines the state that flows through the LangGraph agent.
"""

from typing import TypedDict, List, Optional, Dict, Annotated
from langchain_core.messages import BaseMessage
import operator


class AgentState(TypedDict):
    """State schema for the tutor agent"""
    
    # Input - Student context
    messages: Annotated[List[BaseMessage], operator.add]
    student_id: str
    board: str
    grade: int
    subject: str
    chapter: str
    
    # Retrieved context
    retrieved_content: Optional[str]
    student_history: Optional[Dict]
    difficulty: Optional[str]  # "Easy", "Medium", "Hard"
    confidence_map: Optional[Dict[str, int]]  # Chapter -> Confidence (1-3)
    quiz_data: Optional[List[Dict]]  # Structured quiz questions
    
    # Task tracking
    current_task: str  # "explain", "quiz", "solve", "summarize"
    quiz_state: Optional[Dict]  # For multi-turn quiz interactions
    practice_session: Optional[Dict]  # For stateful practice sessions
    
    # Output
    response: str
    next_action: str  # "continue", "end", "wait_for_answer"
    
    # Session & Observability
    last_activity: Optional[str] # ISO format timestamp
    session_error: Optional[str]
