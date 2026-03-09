"""
Agent Tools

Tools that the LangGraph agent can use to interact with the system.
"""

from typing import Dict, List, Optional
from langchain_core.tools import tool
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag_service import BoardSpecificRAG
from media.video_service import VideoGenerator


# Initialize RAG system (singleton)
_rag_system = None
_video_generator = None

def get_rag_system():
    global _rag_system
    if _rag_system is None:
        _rag_system = BoardSpecificRAG(persist_directory="./rag/db")
    return _rag_system

def get_video_generator():
    global _video_generator
    if _video_generator is None:
        _video_generator = VideoGenerator()
    return _video_generator


@tool
def search_textbook(query: str, board: str, grade: int, subject: str) -> str:
    """
    Search textbook content using RAG system.
    
    Args:
        query: The search query
        board: Education board (e.g., "CBSE", "Maharashtra")
        grade: Grade level (9-12)
        subject: Subject name
        
    Returns:
        Relevant textbook content as a string
    """
    try:
        rag = get_rag_system()
        results = rag.retrieve_content(
            query=query,
            board=board,
            grade=grade,
            subject=subject
        )
        
        if results and results['documents'] and len(results['documents'][0]) > 0:
            # Combine top results
            content_parts = []
            for i, doc in enumerate(results['documents'][0][:3]):  # Top 3 results
                metadata = results['metadatas'][0][i]
                content_parts.append(f"[{metadata['chapter']}, Page {metadata['page']}]\n{doc}")
            
            return "\n\n---\n\n".join(content_parts)
        else:
            return "No specific textbook content found. Use general curriculum knowledge."
    except Exception as e:
        return f"Error retrieving content: {str(e)}"


@tool
def generate_video_lesson(topic: str, content: str = None) -> str:
    """
    Generate a short educational video lesson on a topic.
    
    Args:
        topic: The topic of the video (e.g., "Newton's First Law")
        content: Optional specific script or content to cover. If None, it will be generated.
        
    Returns:
        Path to the generated video file.
    """
    try:
        video_gen = get_video_generator()
        video_path = video_gen.generate_video(topic, script=content)
        if video_path:
            return f"Video generated successfully: {video_path}"
        else:
            return "Failed to generate video."
    except Exception as e:
        return f"Error generating video: {str(e)}"


@tool
def validate_answer(question: str, student_answer: str, correct_concept: str) -> Dict:
    """
    Validate a student's answer to a question.
    
    Args:
        question: The question asked
        student_answer: Student's answer
        correct_concept: The correct concept/answer
        
    Returns:
        Dict with 'is_correct' (bool), 'feedback' (str), 'score' (float 0-1)
    """
    # Simple validation logic (can be enhanced with LLM)
    student_lower = student_answer.lower().strip()
    concept_lower = correct_concept.lower().strip()
    
    # Check if key concepts are present
    if concept_lower in student_lower:
        return {
            "is_correct": True,
            "feedback": "Correct! Good understanding of the concept.",
            "score": 1.0
        }
    elif any(word in student_lower for word in concept_lower.split()):
        return {
            "is_correct": False,
            "feedback": "Partially correct. You have some understanding but missing key details.",
            "score": 0.5
        }
    else:
        return {
            "is_correct": False,
            "feedback": "Incorrect. Review the concept and try again.",
            "score": 0.0
        }


@tool
def create_hint(question: str, student_answer: str, correct_concept: str) -> str:
    """
    Generate a hint for a student without giving away the answer.
    
    Args:
        question: The question
        student_answer: Student's incorrect answer
        correct_concept: The correct concept
        
    Returns:
        A helpful hint as a string
    """
    # Simple hint generation (can be enhanced with LLM)
    hints = [
        f"Think about the key concept related to {correct_concept.split()[0]}.",
        "Review the textbook section on this topic.",
        "Consider the definition and formula carefully.",
        "What are the main components of this concept?"
    ]
    
    # Return first hint (can be made more sophisticated)
    return hints[0]


@tool  
def get_student_progress(student_id: str, subject: str) -> Dict:
    """
    Retrieve student's learning history and performance.
    
    Args:
        student_id: Student's device ID
        subject: Subject name
        
    Returns:
        Dict with progress information
    """
    # Placeholder - would query database in production
    return {
        "total_questions_answered": 0,
        "correct_answers": 0,
        "accuracy": 0.0,
        "weak_topics": [],
        "strong_topics": [],
        "last_activity": None
    }


@tool
def track_performance(student_id: str, subject: str, chapter: str, 
                     score: float, topics: List[str]) -> str:
    """
    Update student progress in database.
    
    Args:
        student_id: Student's device ID
        subject: Subject name
        chapter: Chapter name
        score: Score (0-1)
        topics: List of topics covered
        
    Returns:
        Confirmation message
    """
    # Placeholder - would update database in production
    return f"Progress tracked: {score*100:.0f}% on {chapter}"


# Export all tools
AGENT_TOOLS = [
    search_textbook,
    generate_video_lesson,
    validate_answer,
    create_hint,
    get_student_progress,
    track_performance
]
