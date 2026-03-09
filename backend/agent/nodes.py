"""
Graph Nodes

Defines the nodes (actions) in the LangGraph agent workflow.
"""

import os
import json
import re
from typing import Dict
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from .state import AgentState
from .tools import search_textbook, generate_video_lesson
from .prompts import ROUTER_PROMPT, EXPLAIN_PROMPT, QUIZ_PROMPT, SOLVE_PROMPT, RECOMMENDATION_PROMPT, EXERCISE_LIST_PROMPT, EXERCISE_SOLVE_PROMPT, PRACTICE_SESSION_PROMPT

import functools
from datetime import datetime

# --- Validation & Safety Helpers ---

def safe_node_wrapper(node_func):
    """Decorator to catch exceptions and prevent agent crash."""
    @functools.wraps(node_func)
    def wrapper(state: AgentState) -> AgentState:
        try:
            return node_func(state)
        except Exception as e:
            print(f"❌ Error in {node_func.__name__}: {e}")
            state["session_error"] = str(e)
            state["response"] = "I encountered a slight issue processing that. Let me try again! 🔄"
            state["next_action"] = "end" # Safe exit
            return state
    return wrapper

def validate_student_context(state: AgentState) -> bool:
    """Ensure student has set board, grade, subject."""
    # Skip validation for greeting/setup intents if needed, but for now enforcing context
    if state.get("current_task") in ["greeting", "off_topic"]:
        return True
        
    required = ["board", "grade", "subject"]
    missing = [k for k in required if not state.get(k)]
    
    if missing:
        state["response"] = f"""
⚠️ **Setup Incomplete**

I need to know your:
{chr(10).join(f"• {m.title()}" for m in missing)}

Please update your profile settings! 📝
"""
        state["next_action"] = "end"
        return False
    return True

def validate_response(response: str) -> bool:
    """Check if response is acceptable quality."""
    if not response or len(response) < 10:
        return False
    
    # Check for JSON leakage
    if response.strip().startswith('{') or response.strip().startswith('['):
        # Allow if it's supposed to be JSON? No, agent nodes usually return text for 'response' field.
        # But 'quiz_node' puts markdown in 'response'.
        pass 
    
    # Check for error messages
    error_keywords = ["unable to process", "openai error", "gemini error", "api key"]
    if any(kw in response.lower() for kw in error_keywords):
        return False
    
    return True

def check_session_timeout(state: AgentState) -> bool:
    """Check if session has timed out (30 mins)."""
    if state.get("last_activity"):
        try:
            last = datetime.fromisoformat(state["last_activity"])
            elapsed = (datetime.utcnow() - last).seconds
            if elapsed > 1800:  # 30 minutes
                return True
        except:
            pass
    return False

# Release 1.0


# Initialize LLM
def get_llm():
    google_key = os.environ.get("GOOGLE_API_KEY")
    openai_key = os.environ.get("OPENAI_API_KEY")

    if openai_key:
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model="gpt-3.5-turbo", api_key=openai_key)
    elif google_key:
        return ChatGoogleGenerativeAI(model="gemini-flash-latest", google_api_key=google_key)
    else:
        raise ValueError("Neither GOOGLE_API_KEY nor OPENAI_API_KEY found in environment")


@safe_node_wrapper
def router_node(state: AgentState) -> AgentState:
    """
    Enhanced routing with confidence scoring and multi-intent handling.
    """
    # 1. Update activity timestamp
    state["last_activity"] = datetime.utcnow().isoformat()
    
    # 2. Check Session Timeout
    if check_session_timeout(state):
        print("🕒 Session timed out. Resetting context.")
        state["messages"] = [] # Clear history
        # state["current_task"] = "greeting" # Maybe force greeting?
        # For now just continue, but context is fresh.

    llm = get_llm()
    from .prompts import ROUTER_PROMPT
    
    last_message = state["messages"][-1].content if state["messages"] else ""
    
    # 3. Check for active practice session (Interrupt logic)
    if state.get("practice_session") and state["practice_session"].get("started"):
        # Check if user wants to quit
        if "stop" in last_message.lower() or "quit" in last_message.lower():
            state["practice_session"] = None # Clear session
            # Fall through to normal routing
        else:
            state["current_task"] = "evaluate_answer"
            state["original_query"] = last_message
            return state

    # 4. Context Validation
    if not validate_student_context(state):
        # Validation failed, response already set in helper
        return state

    # Use the enhanced prompt from prompts.py
    prompt = ROUTER_PROMPT.format(
        board=state.get("board", ""),
        grade=state.get("grade", 0),
        subject=state.get("subject", ""),
        chapter=state.get("chapter", ""),
        message=last_message
    )
    
    response = llm.invoke([HumanMessage(content=prompt)])
    
    # Robust extraction
    if isinstance(response.content, list):
        intent = response.content[0].get("text", "learn") if response.content else "learn"
    elif isinstance(response.content, str):
        intent = response.content
    else:
        intent = str(response.content)
    
    intent = intent.strip().lower()
    
    # Validate
    valid_intents = ["learn", "doubt", "practice", "quiz", "solve", "summarize", 
                     "video", "recommend", "exercise", "greeting", "off_topic", "progress", "evaluate_answer"]
    
    if intent not in valid_intents:
        # Log this for monitoring
        print(f"⚠️ Invalid intent '{intent}' for message: {last_message[:50]}...")
        intent = "learn"  # Safe default
    
    state["current_task"] = intent
    state["original_query"] = last_message
    
    return state


@safe_node_wrapper
def retrieve_node(state: AgentState) -> AgentState:
    """
    Retrieve relevant textbook content using RAG with robust fallback.
    """
    # Get the last message as query
    query = state["messages"][-1].content if state["messages"] else ""
    
    try:
        # Use the search_textbook tool
        content = search_textbook.invoke({
            "query": query,
            "board": state.get("board", ""),
            "grade": state.get("grade", 0),
            "subject": state.get("subject", "")
        })
        
        if not content or len(content) < 50:
            # Fallback: Use general knowledge
            content = f"General knowledge about {query} for Grade {state.get('grade', 0)} students."
            print(f"⚠️ Low RAG content, using fallback for: {query}")
        
        state["retrieved_content"] = content
        
    except Exception as e:
        print(f"⚠️ RAG retrieval failed: {e}")
        state["retrieved_content"] = f"General curriculum knowledge about {query}."
    
    return state


def off_topic_node(state: AgentState) -> AgentState:
    """
    Handle off-topic or out-of-subject queries.
    """
    llm = get_llm()
    from .prompts import OFF_TOPIC_PROMPT
    
    message = state["messages"][-1].content if state["messages"] else ""
    
    prompt = OFF_TOPIC_PROMPT.format(
        message=message,
        subject=state.get("subject", "your studies"),
        chapter=state.get("chapter", "this chapter")
    )
    
    response = llm.invoke([HumanMessage(content=prompt)])
    
    state["response"] = response.content
    state["next_action"] = "end"
    return state


def greeting_node(state: AgentState) -> AgentState:
    """
    Handle greetings and casual chat.
    """
    llm = get_llm()
    from .prompts import GREETING_PROMPT
    
    message = state["messages"][-1].content if state["messages"] else ""
    
    prompt = GREETING_PROMPT.format(
        message=message,
        chapter=state.get("chapter", "Current context")
    )
    
    response = llm.invoke([HumanMessage(content=prompt)])
    
    state["response"] = response.content
    state["next_action"] = "end"
    return state


@safe_node_wrapper
def explain_node(state: AgentState) -> AgentState:
    """
    Generate explanation with subject-aware context handling.
    """
    llm = get_llm()
    from .prompts import EXPLAIN_PROMPT, SUBJECT_CHECK_PROMPT
    
    question = state["messages"][-1].content if state["messages"] else ""
    content = state.get("retrieved_content", "")
    
    current_subject = state.get("subject", "")
    current_chapter = state.get("chapter", "")
    
    # CRITICAL: Detect subject mismatch
    subject_check_prompt = SUBJECT_CHECK_PROMPT.format(
        subject=current_subject,
        chapter=current_chapter,
        question=question
    )

    subject_check = llm.invoke([HumanMessage(content=subject_check_prompt)])
    subject_check_result = subject_check.content.strip()
    
    if "DIFFERENT:" in subject_check_result:
        try:
            detected_subject = subject_check_result.split("DIFFERENT:")[1].strip()
            
            # Acknowledge subject switch
            acknowledgment = f"""📚 **Subject Switch Detected**

I notice you're asking about **{detected_subject}**, but we're currently in **{current_subject}** (Chapter: {current_chapter}).

Let me help you with {detected_subject} anyway! Here's the explanation:

---

"""
            
            # Now retrieve content for the NEW subject
            # We need to search without subject filter or with detected subject
            from .tools import search_textbook
            
            new_content = search_textbook.invoke({
                "query": question,
                "board": state.get("board", ""),
                "grade": state.get("grade", 0),
                "subject": detected_subject  # Use detected subject
            })
            
            content = new_content
            
            # Update state temporarily (don't permanently change subject)
            explanation_subject = detected_subject
            explanation_chapter = "General"
        except Exception as e:
            # Fallback if parsing fails
            print(f"Error parsing subject switch: {e}")
            acknowledgment = ""
            explanation_subject = current_subject
            explanation_chapter = current_chapter
        
    else:
        acknowledgment = ""
        explanation_subject = current_subject
        explanation_chapter = current_chapter
    
    # Create explanation prompt
    prompt = EXPLAIN_PROMPT.format(
        board=state.get("board", ""),
        grade=state.get("grade", 0),
        subject=explanation_subject,
        chapter=explanation_chapter,
        topic=question,
        content=content,
        question=question,
        suggest_next_logical_topic=suggest_next_topic(state)
    )
    
    response = llm.invoke([HumanMessage(content=prompt)])
    
    # Combine acknowledgment + explanation
    final_response = acknowledgment + response.content
    
    state["response"] = final_response
    state["next_action"] = "end"
    
    return state


from pydantic import BaseModel, Field
from typing import List

class QuizQuestionModel(BaseModel):
    question: str = Field(description="The question text")
    options: List[str] = Field(description="List of 4 options")
    correctOptionIndex: int = Field(description="Zero-based index of the correct option")
    explanation: str = Field(description="Explanation for the correct answer")
    difficulty: str = Field(description="Difficulty level (easy, medium, hard)")
    topic: str = Field(description="The specific topic chapter/concept")

class QuizResponseModel(BaseModel):
    questions: List[QuizQuestionModel] = Field(description="List of quiz questions")


def generate_quiz_questions(board: str, grade: int, subject: str, chapter: str, topic: str, difficulty: str, content: str) -> List[dict]:
    """
    Standalone function to generate quiz questions using structured output.
    """
    try:
        llm = get_llm()
        
        # Create quiz prompt
        prompt = QUIZ_PROMPT.format(
            board=board,
            grade=grade,
            subject=subject,
            chapter=chapter,
            content=content,
            topic=topic, 
            difficulty=difficulty
        )
        
        # Call LLM with structured output
        structured_llm = llm.with_structured_output(QuizResponseModel)
        response = structured_llm.invoke([HumanMessage(content=prompt)])
        
        if response and response.questions:
            return [q.model_dump() for q in response.questions]
        else:
            raise ValueError("No questions generated in structured output")
    except Exception as e:
        print(f"Error in generate_quiz_questions: {e}")
        # Fallback
        return [
            {
                "question": f"What is the main concept of {topic}?",
                "options": ["Option A", "Option B", "Option C", "Option D"],
                "correctOptionIndex": 0,
                "explanation": "This is a fallback question.",
                "difficulty": difficulty,
                "topic": topic
            }
        ]


@safe_node_wrapper
def quiz_node(state: AgentState) -> AgentState:
    """
    Generate quiz with BOTH structured data AND user-friendly display.
    """
    message = state["messages"][-1].content if state["messages"] else ""
    content = state.get("retrieved_content", "General curriculum knowledge")
    
    # Extract difficulty
    msg_lower = message.lower()
    if "easy" in msg_lower:
        difficulty_val = "easy"
    elif "hard" in msg_lower:
        difficulty_val = "hard"
    else:
        difficulty_val = "medium"
    
    state["difficulty"] = difficulty_val
    
    # Extract count (default 5)
    import re
    count_match = re.search(r'(\d+)\s*question', msg_lower)
    question_count = int(count_match.group(1)) if count_match else 5
    question_count = min(question_count, 10)  # Max 10
    
    questions = generate_quiz_questions(
        board=state.get("board", ""),
        grade=state.get("grade", 0),
        subject=state.get("subject", ""),
        chapter=state.get("chapter", "General"),
        topic=message,
        difficulty=difficulty_val,
        content=content
    )
    
    # Store structured data
    state["quiz_data"] = questions
    
    # Create user-friendly display
    formatted_quiz = f"""📝 **Quiz Ready: {state.get('chapter', 'General')}**

I've prepared {len(questions)} {difficulty_val} questions for you. Take your time and think through each one! 💪

"""
    
    for i, q in enumerate(questions, 1):
        formatted_quiz += f"""
**Question {i}** ({q.get('difficulty', 'medium')})
{q['question']}

A) {q['options'][0]}
B) {q['options'][1]}
C) {q['options'][2]}
D) {q['options'][3]}

---
"""
    
    formatted_quiz += """
**How to Answer:**
Reply with your answers like: "1-A, 2-B, 3-C" etc.
Or answer one by one! I'll give you instant feedback. 😊

Ready? Let's go! 🚀
"""
    
    state["response"] = formatted_quiz
    state["next_action"] = "end"
    
    return state


def get_mock_weightage(state: AgentState) -> str:
    """
    Get mock weightage data for demonstration if not available in DB.
    """
    # In a real app, this would query a database of exam blueprints
    return "Chapter 1: 10 marks\nChapter 2: 15 marks\nChapter 3: 8 marks\nOthers: 5-7 marks each"


def recommend_node(state: AgentState) -> AgentState:
    """
    Generate a prioritized learning plan based on confidence and weightage.
    """
    llm = get_llm()
    
    confidence_map = state.get("confidence_map", {})
    if not confidence_map:
        # If no confidence map provided, use a placeholder or ask for survey
        state["response"] = "Please complete the diagnostic survey first so I can personalize your plan."
        state["next_action"] = "end"
        return state
        
    formatted_confidence = "\n".join([f"{ch}: {conf}" for ch, conf in confidence_map.items()])
    weightage_data = get_mock_weightage(state)
    
    prompt = RECOMMENDATION_PROMPT.format(
        board=state.get("board", ""),
        grade=state.get("grade", 0),
        subject=state.get("subject", ""),
        confidence_map=formatted_confidence,
        weightage_data=weightage_data
    )
    
    response = llm.invoke([HumanMessage(content=prompt)])
    
    state["response"] = response.content
    state["next_action"] = "end"
    return state


def solve_node(state: AgentState) -> AgentState:
    """
    Guide student through problem-solving (step-by-step).
    """
    llm = get_llm()
    
    # Get problem from message
    problem = state["messages"][-1].content if state["messages"] else ""
    content = state.get("retrieved_content", "General curriculum knowledge")
    
    # Create solve prompt
    prompt = SOLVE_PROMPT.format(
        board=state.get("board", ""),
        grade=state.get("grade", 0),
        subject=state.get("subject", ""),
        chapter=state.get("chapter", "General"),
        content=content,
        problem=problem
    )
    
    # Generate guidance
    response = llm.invoke([HumanMessage(content=prompt)])
    
    state["response"] = response.content
    state["next_action"] = "end"
    return state


def summarize_node(state: AgentState) -> AgentState:
    """
    Summarize a topic or chapter.
    """
    # For now, treat as explain
    return explain_node(state)


def video_node(state: AgentState) -> AgentState:
    """
    Generate a video lesson.
    """
    # Get topic from message
    message = state["messages"][-1].content if state["messages"] else ""
    topic = state.get("chapter", "general topic")
    
    # Use the generate_video_lesson tool
    # We pass the message as content suggestion or let it generate script based on topic
    result = generate_video_lesson.invoke({
        "topic": topic,
        "content": f"Topic: {topic}. User Request: {message}"
    })
    
    # The result is a string path or error message
    # If successful, it returns "Video generated successfully: backend/media/videos/..."
    
    if "successfully" in result:
        # Extract path
        path = result.split(": ")[1].strip()
        state["response"] = f"Here is a video lesson I created for you about {topic}:\n\n[VIDEO: {path}]"
    else:
        state["response"] = f"I tried to make a video but ran into an issue: {result}"
        
    state["next_action"] = "end"
    return state


def exercise_node(state: AgentState) -> AgentState:
    """
    Generate an exercise list or solve an exercise using retrieved content.
    """
    llm = get_llm()
    
    # Get question and content
    question = state["messages"][-1].content if state["messages"] else ""
    content = state.get("retrieved_content", "No textbook content found for this chapter.")
    
    # Determine if we are listing or solving
    if "[EXERCISE:LIST]" in question:
        prompt = EXERCISE_LIST_PROMPT.format(
            board=state.get("board", ""),
            grade=state.get("grade", 0),
            subject=state.get("subject", ""),
            chapter=state.get("chapter", "General"),
            content=content
        )
    else:
        # Solving a specific exercise
        # Extract exercise name from [EXERCISE:...] tag if possible
        match = re.search(r"\[EXERCISE:(.*?)\]", question)
        exercise_name = match.group(1) if match else "Textbook Exercise"
        
        prompt = EXERCISE_SOLVE_PROMPT.format(
            board=state.get("board", ""),
            grade=state.get("grade", 0),
            subject=state.get("subject", ""),
            chapter=state.get("chapter", "General"),
            exercise=exercise_name,
            content=content
        )
    
    # Generate response
    response = llm.invoke([HumanMessage(content=prompt)])
    
    state["response"] = response.content
    state["next_action"] = "end"
    return state


@safe_node_wrapper
def practice_node(state: AgentState) -> AgentState:
    """
    Handle stateful conversational practice sessions.
    """
    llm = get_llm()
    import json
    
    question = state["messages"][-1].content if state["messages"] else ""
    content = state.get("retrieved_content", "")
    
    # Initialize practice session if new
    if "practice_session" not in state or state["practice_session"] is None:
        state["practice_session"] = {
            "topic": state.get("chapter", "General"),
            "question_number": 0,
            "total_questions": 5,
            "correct": 0,
            "incorrect": 0,
            "questions_asked": [],
            "answers_given": [],
            "started": True
        }
    
    session = state["practice_session"]
    
    # Check if session complete
    if session["question_number"] >= session["total_questions"]:
        # Generate summary
        accuracy = (session["correct"] / session["total_questions"]) * 100 if session["total_questions"] > 0 else 0
        
        summary = f"""
🎉 **Practice Session Complete!**

📊 **Your Performance:**
- Questions Attempted: {session['total_questions']}
- Correct: {session['correct']} ✅
- Incorrect: {session['incorrect']} ❌
- Accuracy: {accuracy:.1f}%

{'🌟 Excellent work!' if accuracy >= 80 else '💪 Good effort! Keep practicing!' if accuracy >= 60 else "📚 Keep learning! You'll get there!"}

**What You Mastered:**
{analyze_performance(session)}

**What to Practice More:**
{identify_weak_areas(session)}

**Next Steps:**
[NEXT_STEP: {suggest_next_topic(state)}]

Ready for another round or want to try a different topic?
"""
        
        state["response"] = summary
        # Reset session
        state["practice_session"] = None
        state["next_action"] = "end"
        return state
    
    # Continue session - generate next question
    session["question_number"] += 1
    current_q_num = session["question_number"]
    
    prompt = f"""You are running a practice session. Generate Question {current_q_num} of {session['total_questions']}.

CONTEXT:
Board: {state.get("board", "")}
Grade: {state.get("grade", 0)}
Subject: {state.get("subject", "")}
Topic: {session['topic']}

PREVIOUS QUESTIONS ASKED:
{json.dumps(session['questions_asked'], indent=2)}

RULES:
- Don't repeat questions
- Match board exam pattern
- Increase difficulty progressively
- Make it conceptual, not just recall
- If it's the first question, start Easy. If later, make it Harder.

TEXTBOOK CONTENT:
{content}

Generate ONLY the question (no options if it's a descriptive question, or 4 options if MCQ).
Format:
**Question {current_q_num}:** [Your question]
[Options if MCQ]

Remember: Don't give the answer yet!"""

    response = llm.invoke([HumanMessage(content=prompt)])
    
    # Store this question
    session["questions_asked"].append(response.content)
    state["practice_session"] = session
    
    # User-friendly output
    previous_response = state.get("response", "")
    new_response = f"""
📝 **Practice Session - Question {current_q_num}/{session['total_questions']}**

{response.content}

---
💡 Take your time! Type your answer when ready.
"""
    if previous_response and "Evaluation:" in previous_response:
        state["response"] = previous_response + "\n\n---\n\n" + new_response
    else:
        state["response"] = new_response
    
    state["next_action"] = "end"
    
    return state


def analyze_performance(session):
    """Analyze what student mastered."""
    # This would analyze question types, topics covered, etc.
    return "• Conceptual understanding questions\n• Application-based problems"


def identify_weak_areas(session):
    """Identify areas needing improvement."""
    return "• Word problems\n• Multi-step calculations"


def suggest_next_topic(state):
    """Suggest next logical topic."""
    current = state.get("chapter", "Topics")
    return f"Advanced Applications of {current}"

@safe_node_wrapper
def evaluate_answer_node(state: AgentState) -> AgentState:
    """
    Evaluate student's answer and provide detailed feedback.
    """
    llm = get_llm()
    
    student_answer = state["messages"][-1].content if state["messages"] else ""
    
    # Get context
    if "practice_session" in state and state["practice_session"]:
        session = state["practice_session"]
        current_question = session["questions_asked"][-1] if session["questions_asked"] else ""
    elif "quiz_data" in state:
        # Evaluating quiz answer
        current_question = "Quiz question"  # Extract from context
    else:
        current_question = state.get("current_question", "")
    
    # Evaluation prompt
    prompt = f"""You are evaluating a student's answer for {state.get("board", "")} Board, Grade {state.get("grade", 0)}.

QUESTION:
{current_question}

STUDENT'S ANSWER:
{student_answer}

TEXTBOOK CONTENT (For reference):
{state.get("retrieved_content", "")}

EVALUATION TASKS:
1. **Correctness Check:**
   - Is the answer correct? (Yes/Partially/No)
   - If partially correct, what's missing?

2. **Mistake Analysis (if wrong):**
   - What type of mistake? (Conceptual gap / Calculation error / Misunderstanding / Incomplete)
   - WHY did this mistake happen?

3. **Detailed Feedback:**
   - What they got RIGHT (be specific!)
   - What needs improvement
   - Show the CORRECT answer with explanation

4. **Constructive Guidance:**
   - How to avoid this mistake next time
   - What concept to revise

5. **Encouragement:**
   - End with a motivating message

FORMAT YOUR RESPONSE:

**Evaluation:**
[Correct ✅ / Partially Correct ⚠️ / Incorrect ❌]

**What You Got Right:**
[Be specific and encouraging]

**What Needs Improvement:**
[Explain the gap clearly]

**The Correct Answer:**
[Show complete solution with steps]

**Why This Mistake Happens:**
[Common reason students make this error]

**How to Improve:**
[Actionable advice]

**Keep Going! 💪**
[Encouraging message]

Evaluate now:"""

    response = llm.invoke([HumanMessage(content=prompt)])
    
    # Update session if in practice mode
    if "practice_session" in state and state["practice_session"]:
        session = state["practice_session"]
        session["answers_given"].append(student_answer)
        
        # Detect if correct from response
        if "Correct ✅" in response.content:
            session["correct"] += 1
        else:
            # Partially correct count as incorrect for strict scoring or maybe half? 
            # For simplicity, let's count as incorrect or just don't increment correct.
            session["incorrect"] += 1
        
        state["practice_session"] = session
    
    state["response"] = response.content
    state["next_action"] = "continue_practice" if "practice_session" in state else "end"
    
    return state

@safe_node_wrapper
def analytics_node(state: AgentState) -> AgentState:
    """
    Generate student performance analytics and insights.
    """
    llm = get_llm()
    
    # This would ideally pull from a database
    # For now, use state-stored history or defaults
    
    student_history = state.get("student_history", {})
    if not student_history:
        student_history = {
            "topics_learned": [],
            "quizzes_taken": [],
            "practice_sessions": [],
            "doubts_asked": []
        }
    
    prompt = f"""You are a Student Performance Analyst.

STUDENT DATA:
Board: {state.get("board", "")}
Grade: {state.get("grade", 0)}
Subject: {state.get("subject", "")}

LEARNING HISTORY:
Topics Learned: {len(student_history.get("topics_learned", []))}
Quizzes Taken: {len(student_history.get("quizzes_taken", []))}
Practice Sessions: {len(student_history.get("practice_sessions", []))}
Recent Doubts: {student_history.get("doubts_asked", [])}

TASK:
Generate a comprehensive student report with:

1. **📊 Progress Summary:**
   - Overall completion of syllabus
   - Study consistency
   - Engagement level

2. **💪 Strengths:**
   - Topics they excel at
   - Question types they handle well

3. **⚠️ Areas Needing Attention:**
   - Weak topics (accuracy < 60%)
   - Common mistake patterns
   - Topics not revised recently

4. **🎯 Personalized Recommendations:**
   - What to focus on this week
   - Suggested practice topics
   - Revision priorities

5. **📈 Improvement Trend:**
   - Getting better / Needs more practice / Stagnant

6. **🔮 Exam Readiness (1-10):**
   - Current readiness score
   - What's needed to reach 9-10

Keep it motivating and actionable!"""

    response = llm.invoke([HumanMessage(content=prompt)])
    
    state["response"] = response.content
    state["next_action"] = "end"
    
    return state

@safe_node_wrapper
def analytics_node(state: AgentState) -> AgentState:
    """
    Generate student performance analytics and insights.
    """
    llm = get_llm()
    
    # This would ideally pull from a database
    # For now, use state-stored history
    
    student_history = state.get("student_history", {
        "topics_learned": [],
        "quizzes_taken": [],
        "practice_sessions": [],
        "doubts_asked": []
    })
    
    # Ensure it's a dict if None
    if student_history is None:
        student_history = {
            "topics_learned": [],
            "quizzes_taken": [],
            "practice_sessions": [],
            "doubts_asked": []
        }
        
    prompt = f"""You are a Student Performance Analyst.

STUDENT DATA:
Board: {state.get("board", "")}
Grade: {state.get("grade", 0)}
Subject: {state.get("subject", "")}

LEARNING HISTORY:
Topics Learned: {len(student_history.get("topics_learned", []))}
Quizzes Taken: {len(student_history.get("quizzes_taken", []))}
Practice Sessions: {len(student_history.get("practice_sessions", []))}
Recent Doubts: {student_history.get("doubts_asked", [])}

TASK:
Generate a comprehensive student report with:

1. **📊 Progress Summary:**
   - Overall completion of syllabus
   - Study consistency
   - Engagement level

2. **💪 Strengths:**
   - Topics they excel at
   - Question types they handle well

3. **⚠️ Areas Needing Attention:**
   - Weak topics (accuracy < 60%)
   - Common mistake patterns
   - Topics not revised recently

4. **🎯 Personalized Recommendations:**
   - What to focus on this week
   - Suggested practice topics
   - Revision priorities

5. **📈 Improvement Trend:**
   - Getting better / Needs more practice / Stagnant

6. **🔮 Exam Readiness (1-10):**
   - Current readiness score
   - What's needed to reach 9-10

Keep it motivating and actionable!"""

    response = llm.invoke([HumanMessage(content=prompt)])
    
    state["response"] = response.content
    state["next_action"] = "end"
    
    return state
