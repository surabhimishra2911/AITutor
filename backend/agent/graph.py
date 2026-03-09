"""
Main Agent Graph

Defines the LangGraph workflow for the AI tutor agent.
"""

from langgraph.graph import StateGraph, END
from .state import AgentState
from .nodes import (
    router_node,
    retrieve_node,
    explain_node,
    quiz_node,
    solve_node,
    summarize_node,
    video_node,
    recommend_node,
    exercise_node,
    practice_node,
    off_topic_node,
    greeting_node,
    evaluate_answer_node,
    analytics_node
)


def route_after_router(state: AgentState) -> str:
    """
    Determine next node based on classified intent.
    """
    task = state.get("current_task", "explain")
    
    # All tasks need content retrieval first
    return "retrieve"


def route_after_retrieve(state: AgentState) -> str:
    """
    Route to appropriate handler after content retrieval.
    """
    task = state.get("current_task", "explain")
    
    if task == "quiz":
        return "quiz"
    elif task == "solve":
        return "solve"
    elif task == "summarize":
        return "summarize"
    elif task == "video":
        return "video"
    elif task == "recommend":
        return "recommend"
    elif task == "exercise":
        return "exercise"
    elif task == "practice":
        return "practice"
    elif task == "off_topic":
        return "off_topic"
    elif task == "greeting":
        return "greeting"
    elif task == "learn" or task == "doubt":
        return "explain"
    elif task == "evaluate_answer":
        return "evaluate_answer"
    else:  # Default to explain
        return "explain"


def create_tutor_agent(checkpointer=None):
    """
    Create and compile the tutor agent graph.
    
    Args:
        checkpointer: Optional persistence layer
        
    Returns:
        Compiled LangGraph agent
    """
    # Create workflow
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("router", router_node)
    workflow.add_node("retrieve", retrieve_node)
    workflow.add_node("explain", explain_node)
    workflow.add_node("quiz", quiz_node)
    workflow.add_node("solve", solve_node)
    workflow.add_node("summarize", summarize_node)
    workflow.add_node("video", video_node)
    workflow.add_node("recommend", recommend_node)
    workflow.add_node("exercise", exercise_node)
    workflow.add_node("practice", practice_node)
    workflow.add_node("evaluate_answer", evaluate_answer_node)
    workflow.add_node("analytics", analytics_node)
    workflow.add_node("off_topic", off_topic_node)
    workflow.add_node("greeting", greeting_node)
    
    # Set entry point
    workflow.set_entry_point("router")
    
    # Add edges
    # Router -> Retrieve (unconditional now)
    workflow.add_edge("router", "retrieve")
    
    # Retrieve -> Specific Node
    workflow.add_conditional_edges(
        "retrieve",
        route_after_retrieve,
        {
            "explain": "explain",
            "quiz": "quiz",
            "solve": "solve",
            "summarize": "summarize",
            "video": "video",
            "recommend": "recommend",
            "exercise": "exercise",
            "practice": "practice",
            "evaluate_answer": "evaluate_answer",
            "analytics": "analytics",
            "off_topic": "off_topic",
            "greeting": "greeting"
        }
    )
    
    # Evaluate -> Practice (Loop back to next question)
    workflow.add_edge("evaluate_answer", "practice")

    # All task nodes end the workflow (except evaluate_answer which loops to practice)
    workflow.add_edge("explain", END)
    workflow.add_edge("quiz", END)
    workflow.add_edge("solve", END)
    workflow.add_edge("summarize", END)
    workflow.add_edge("video", END)
    workflow.add_edge("recommend", END)
    workflow.add_edge("exercise", END)
    workflow.add_edge("practice", END)
    workflow.add_edge("analytics", END)
    workflow.add_edge("off_topic", END)
    workflow.add_edge("greeting", END)
    
    # Compile and return
    return workflow.compile(checkpointer=checkpointer)
