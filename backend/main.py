import os
import json
from datetime import datetime
from typing import List, Optional

from fastapi import FastAPI, Depends, HTTPException, Query, Request
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

from .models import Base, Board, SyllabusEntry, Topic, Content, StudentProfile, ProgressSnapshot
from .rag_service import BoardSpecificRAG
from langgraph.checkpoint.memory import MemorySaver
from backend.agent.graph import create_tutor_agent

# Initialize Global State Memory and Agent
state_memory = MemorySaver()
tutor_graph = create_tutor_agent(checkpointer=state_memory)


# --- Database Setup ---
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "AITutor.Api", "aitutor.db")
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Initialize RAG System
rag_system = BoardSpecificRAG(persist_directory=os.path.join(os.path.dirname(__file__), "..", "rag", "db"))

app = FastAPI(title="AI Tutor Python Backend")

from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from fastapi import Request
from fastapi.staticfiles import StaticFiles
import logging

# Set up logging to stdout
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Mount media directory
media_path = os.path.join(os.path.dirname(__file__), "media")
os.makedirs(media_path, exist_ok=True)
app.mount("/media", StaticFiles(directory=media_path), name="media")

@app.middleware("http")
async def log_requests(request: Request, call_next):
    body = await request.body()
    logger.info(f"REQUEST BODY: {body.decode()}")
    response = await call_next(request)
    return response

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_selected_subjects_list(profile):
    try:
        if profile.SelectedSubjectsJson:
            subs = json.loads(profile.SelectedSubjectsJson)
            if isinstance(subs, list) and len(subs) > 0:
                # Add primary subject if missing
                if profile.Subject and profile.Subject not in subs:
                    subs.append(profile.Subject)
                return subs
    except Exception as e:
        print(f"Error deserializing subjects: {e}")
    
    # Fallback to single primary subject
    if profile.Subject:
        return [profile.Subject]
    return []

# --- Schemas (Pydantic) ---
class BoardDto(BaseModel):
    Id: str = Field(..., alias="id")
    Name: str = Field(..., alias="name")
    Website: str = Field("", alias="website")

    class Config:
        populate_by_name = True
        from_attributes = True

class ChapterDto(BaseModel):
    Number: int = Field(..., alias="number")
    Name: str = Field(..., alias="name")
    Topics: List[str] = Field([], alias="topics")
    EstimatedHours: int = Field(1, alias="estimatedHours")
    Difficulty: str = Field("medium", alias="difficulty")

    class Config:
        populate_by_name = True

class UnitDto(BaseModel):
    Number: int = Field(..., alias="number")
    Name: str = Field(..., alias="name")
    Weightage: str = Field("", alias="weightage")
    Chapters: List[ChapterDto] = Field([], alias="chapters")

    class Config:
        populate_by_name = True

class SyllabusDto(BaseModel):
    Subject: str = Field(..., alias="subject")
    TextbookName: str = Field(..., alias="textbookName")
    Units: List[UnitDto] = Field([], alias="units")

    class Config:
        populate_by_name = True

class StudentProfileDto(BaseModel):
    DeviceId: str = Field(..., alias="deviceId")
    Email: Optional[str] = Field(None, alias="email")
    Pin: Optional[str] = Field(None, alias="pin")
    Board: Optional[str] = Field("", alias="board")
    ClassLevel: Optional[int] = Field(0, alias="classLevel")
    Subject: Optional[str] = Field("", alias="subject")
    Chapter: Optional[str] = Field("", alias="chapter")
    SelectedSubjects: List[str] = Field(default_factory=list, alias="selectedSubjects")
    UpdatedAt: Optional[str] = Field(None, alias="updatedAt")

    class Config:
        populate_by_name = True

class ProgressSnapshotDto(BaseModel):
    DeviceId: str = Field(..., alias="deviceId")
    QuestionsAsked: Optional[int] = Field(0, alias="questionsAsked")
    ChaptersVisitedJson: Optional[str] = Field("[]", alias="chaptersVisitedJson")
    LastActivityLabel: Optional[str] = Field("", alias="lastActivityLabel")
    UpdatedAt: Optional[str] = Field(None, alias="updatedAt")

    class Config:
        populate_by_name = True

class ChatRequestDto(BaseModel):
    DeviceId: str = Field(..., alias="deviceId")
    Message: str = Field(..., alias="message")
    Board: Optional[str] = Field("", alias="board")
    ClassLevel: Optional[int] = Field(0, alias="classLevel")
    Subject: Optional[str] = Field("", alias="subject")
    Chapter: Optional[str] = Field("", alias="chapter")
    Language: str = Field("en", alias="language")

    class Config:
        populate_by_name = True

class ChatResponseDto(BaseModel):
    Reply: str = Field(..., alias="reply")
    At: datetime = Field(..., alias="at")

    class Config:
        populate_by_name = True

class AuthRequestDto(BaseModel):
    Email: str = Field(..., alias="email")
    Pin: str = Field(..., alias="pin")
    DeviceId: Optional[str] = Field(None, alias="deviceId")

    class Config:
        populate_by_name = True

class TranslateRequestDto(BaseModel):
    Text: str = Field(..., alias="text")
    TargetLanguage: str = Field(..., alias="targetLanguage")

    class Config:
        populate_by_name = True

class TTSRequestDto(BaseModel):
    Text: str = Field(..., alias="text")
    Language: str = Field("en", alias="language")

    class Config:
        populate_by_name = True
        from_attributes = True

class FeedbackRequestDto(BaseModel):
    DeviceId: str = Field(..., alias="deviceId")
    Message: str = Field(..., alias="message")
    Feedback: str = Field(..., alias="feedback")
    Board: Optional[str] = Field("", alias="board")
    ClassLevel: Optional[int] = Field(0, alias="classLevel")
    Subject: Optional[str] = Field("", alias="subject")
    Chapter: Optional[str] = Field("", alias="chapter")

    class Config:
        populate_by_name = True

# --- Endpoints ---

@app.get("/")
def read_root():
    return "AITutor Python API is running!"

@app.get("/api/health")
def health_check():
    return {"status": "ok", "time": datetime.utcnow()}

@app.get("/api/quiz/test")
def test_quiz_route():
    return {"status": "Quiz route reached!"}

@app.post("/api/tutor/feedback")
def submit_feedback(dto: FeedbackRequestDto):
    # For now, we just log it. In a real app, we'd save to a 'Feedback' table.
    logger.info(f"FEEDBACK RECEIVED: Device:{dto.DeviceId}, Feedback:{dto.Feedback}, Sub:{dto.Subject}, Msg: {dto.Message[:100]}...")
    return {"status": "success", "message": "Feedback received"}

@app.get("/api/boards", response_model=List[BoardDto])
def get_boards(db: Session = Depends(get_db)):
    return db.query(Board).all()

@app.get("/api/subjects")
def get_subjects(board: str, grade: int, db: Session = Depends(get_db)):
    subjects = db.query(SyllabusEntry.Subject).filter(
        SyllabusEntry.BoardId == board,
        SyllabusEntry.Grade == grade
    ).distinct().all()
    return [s[0] for s in subjects]

@app.get("/api/syllabus/{board}/{grade}/{subject}")
def get_syllabus(board: str, grade: int, subject: str, db: Session = Depends(get_db)):
    entries = db.query(SyllabusEntry).filter(
        SyllabusEntry.BoardId == board,
        SyllabusEntry.Grade == grade,
        SyllabusEntry.Subject == subject
    ).order_by(SyllabusEntry.UnitNumber, SyllabusEntry.ChapterNumber).all()

    if not entries:
        raise HTTPException(status_code=404, detail="Syllabus not found")

    # Group by units
    units_map = {}
    for entry in entries:
        if entry.UnitNumber not in units_map:
            units_map[entry.UnitNumber] = {
                "Number": entry.UnitNumber,
                "Name": entry.UnitName,
                "Weightage": entry.Weightage,
                "Chapters": []
            }
        
        # Fetch topics for this chapter
        # In the C# version chapter is just a record, topics are linked by SyllabusEntryId
        topics = db.query(Topic).filter(Topic.SyllabusEntryId == entry.Id).order_by(Topic.Order).all()
        first_topic = topics[0] if topics else None
        
        units_map[entry.UnitNumber]["Chapters"].append({
            "Number": entry.ChapterNumber,
            "Name": entry.ChapterName,
            "Topics": [t.Name for t in topics],
            "EstimatedHours": first_topic.EstimatedHours if first_topic else 1,
            "Difficulty": first_topic.Difficulty if first_topic else "medium"
        })

    return {
        "Subject": subject,
        "TextbookName": entries[0].TextbookName,
        "Units": list(units_map.values())
    }

@app.get("/api/profile", response_model=StudentProfileDto)
def get_profile(deviceId: str, db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter(StudentProfile.DeviceId == deviceId).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return StudentProfileDto(
        deviceId=profile.DeviceId,
        email=profile.Email,
        pin=profile.Pin,
        board=profile.Board,
        classLevel=profile.ClassLevel,
        subject=profile.Subject,
        chapter=profile.Chapter,
        selectedSubjects=get_selected_subjects_list(profile),
        updatedAt=profile.UpdatedAt.isoformat() if profile.UpdatedAt else None
    )

@app.post("/api/profile")
def save_profile(dto: StudentProfileDto, db: Session = Depends(get_db)):
    print(f"Saving profile: {dto.DeviceId}, Subjects: {dto.SelectedSubjects}, Primary: {dto.Subject}")
    # Try finding by Email first if provided
    profile = None
    if dto.Email:
        profile = db.query(StudentProfile).filter(StudentProfile.Email == dto.Email).first()
    
    if not profile:
        profile = db.query(StudentProfile).filter(StudentProfile.DeviceId == dto.DeviceId).first()
        
    if not profile:
        print(f"Creating NEW profile for {dto.DeviceId}")
        profile = StudentProfile(DeviceId=dto.DeviceId)
        db.add(profile)
    
    profile.Board = dto.Board
    profile.ClassLevel = dto.ClassLevel
    profile.Subject = dto.Subject
    profile.Chapter = dto.Chapter
    profile.Email = dto.Email
    profile.Pin = dto.Pin
    
    # Ensure SelectedSubjects is never effectively empty if we have a primary subject
    subs = dto.SelectedSubjects or []
    if not subs and dto.Subject:
        subs = [dto.Subject]
    
    if subs:
        print(f"Updating SelectedSubjectsJson to: {subs}")
        profile.SelectedSubjectsJson = json.dumps(subs)
    else:
        print("Warning: Both SelectedSubjects and Subject are empty.")
        
    profile.UpdatedAt = datetime.utcnow()
    
    db.commit()
    return {"status": "ok"}

@app.post("/api/auth/register")
def register(dto: StudentProfileDto, db: Session = Depends(get_db)):
    # Check if email exists
    if dto.Email:
        existing = db.query(StudentProfile).filter(StudentProfile.Email == dto.Email).first()
        if existing:
            raise HTTPException(status_code=400, detail="Email already registered")
    
    # Try to find existing guest profile for this device to upgrade it
    profile = db.query(StudentProfile).filter(StudentProfile.DeviceId == dto.DeviceId).first()
    
    if profile:
        # Upgrade existing guest profile
        profile.Email = dto.Email
        profile.Pin = dto.Pin
        
        # CRITICAL: Even when upgrading a guest profile, we reset Board and Grade
        # to ensure the "New Account" experience includes the onboarding selection flow.
        profile.Board = ""
        profile.ClassLevel = 0
        profile.Subject = ""
        profile.Chapter = ""
        profile.SelectedSubjectsJson = "[]"
    else:
        # Create new profile
        # CRITICAL: We force Board and ClassLevel to be empty/0 for new registrations
        # to ensure the student goes through the onboarding selection screens.
        
        profile = StudentProfile(
            DeviceId=dto.DeviceId,
            Email=dto.Email,
            Pin=dto.Pin,
            Board="", # Force empty
            ClassLevel=0, # Force 0
            Subject="",
            Chapter="",
            SelectedSubjectsJson="[]"
        )
        db.add(profile)
    
    profile.UpdatedAt = datetime.utcnow()
    print(f"[DEBUG] Registering profile: ID={profile.Id}, Email={profile.Email}, Device={profile.DeviceId}")
    print(f"[DEBUG] Profile state BEFORE commit: Board='{profile.Board}', Class={profile.ClassLevel}, Subject='{profile.Subject}'")
    
    db.commit()
    db.refresh(profile)

    print(f"[DEBUG] Profile state AFTER refresh: Board='{profile.Board}', Class={profile.ClassLevel}")
    
    return StudentProfileDto(
        deviceId=profile.DeviceId,
        email=profile.Email,
        pin=profile.Pin,
        board=profile.Board,
        classLevel=profile.ClassLevel,
        subject=profile.Subject,
        chapter=profile.Chapter,
        selectedSubjects=get_selected_subjects_list(profile),
        updatedAt=profile.UpdatedAt.isoformat() if profile.UpdatedAt else None
    )

@app.post("/api/auth/login")
def login(req: AuthRequestDto, db: Session = Depends(get_db)):
    profile = db.query(StudentProfile).filter(StudentProfile.Email == req.Email).first()
    if not profile or profile.Pin != req.Pin:
        raise HTTPException(status_code=401, detail="Invalid email or pin")
    
    # Optionally update device ID to the current one
    if req.DeviceId:
        profile.DeviceId = req.DeviceId
        db.commit()

    return StudentProfileDto(
        deviceId=profile.DeviceId,
        email=profile.Email,
        pin=profile.Pin,
        board=profile.Board,
        classLevel=profile.ClassLevel,
        subject=profile.Subject,
        chapter=profile.Chapter,
        selectedSubjects=get_selected_subjects_list(profile),
        updatedAt=profile.UpdatedAt.isoformat() if profile.UpdatedAt else None
    )

@app.get("/api/progress", response_model=ProgressSnapshotDto)
def get_progress(deviceId: str, db: Session = Depends(get_db)):
    # Find by DeviceId or link via Profile
    progress = db.query(ProgressSnapshot).filter(ProgressSnapshot.DeviceId == deviceId).first()
    if not progress:
        raise HTTPException(status_code=404, detail="Progress not found")
    return ProgressSnapshotDto(
        deviceId=progress.DeviceId,
        questionsAsked=progress.QuestionsAsked,
        chaptersVisitedJson=progress.ChaptersVisitedJson,
        lastActivityLabel=progress.LastActivityLabel,
        updatedAt=progress.UpdatedAt.isoformat() if progress.UpdatedAt else None
    )

@app.post("/api/progress")
def save_progress(dto: ProgressSnapshotDto, db: Session = Depends(get_db)):
    progress = db.query(ProgressSnapshot).filter(ProgressSnapshot.DeviceId == dto.DeviceId).first()
    if not progress:
        progress = ProgressSnapshot(DeviceId=dto.DeviceId)
        db.add(progress)
        
    progress.QuestionsAsked = dto.QuestionsAsked
    progress.ChaptersVisitedJson = dto.ChaptersVisitedJson
    progress.LastActivityLabel = dto.LastActivityLabel
    progress.UpdatedAt = datetime.utcnow()
    
    # Try linking to profile
    profile = db.query(StudentProfile).filter(StudentProfile.DeviceId == dto.DeviceId).first()
    if profile:
        progress.StudentId = profile.Id

    db.commit()
    return {"status": "ok"}

# --- AI Tutor Chat ---
@app.post("/api/tutor/chat", response_model=ChatResponseDto)
def tutor_chat(req: ChatRequestDto, db: Session = Depends(get_db)):
    # 1. Retrieve Context from RAG
    try:
        results = rag_system.retrieve_content(
            query=req.Message,
            board=req.Board,
            grade=req.ClassLevel,
            subject=req.Subject
        )
    except Exception as e:
        print(f"RAG Retrieval Error: {e}")
        results = None
    
    content_text = ""
    source_info = "Official Textbook"

    # --- VIDEO BYPASS TRICK ---
    # If the user asks for a video and keys are dead, we bypass the agent/LLM entirely
    # and use our new Wikipedia-powered video generator directly.
    if "video" in req.Message.lower() or "generate" in req.Message.lower() and "motion" in req.Message.lower():
        try:
            print("[Main] Video request detected. Attempting direct generation...")
            # Extract topic (naive)
            topic = req.Message.replace("video", "").replace("generate", "").replace("Can you", "").replace("for", "").strip()
            if len(topic) < 3: topic = req.Chapter or "Science"
            
            from backend.media.video_service import VideoGenerator
            vg = VideoGenerator()
            video_path = vg.generate_video(topic)
            
            if video_path:
                return {
                    "Reply": f"I've created a video lesson about {topic} for you!\n\n[VIDEO: {video_path}]",
                    "At": datetime.utcnow()
                }
        except Exception as e:
            print(f"[Main] Direct video generation failed: {e}")
            # Fall through to normal logic
    # ---------------------------
    
    if results and results['documents'] and len(results['documents'][0]) > 0:
        content_text = results['documents'][0][0]
        metadata = results['metadatas'][0][0]
        source_info = f"{metadata['chapter']}, Page {metadata['page']}"
        has_content = True
    else:
        content_text = "Textbook content is being prepared for this chapter."
        has_content = False

    # Determine target language instruction
    lang_instruction = "Answer in English."
    if req.Language == "hi" or (req.Subject and "hindi" in req.Subject.lower()):
        lang_instruction = "IMPORTANT: Answer NATIVELY in Hindi script (Devanagari). Use English technical terms in brackets only if absolutely necessary."

    # 2. Construct Prompt
    if has_content:
        prompt = f"""
You are an expert tutor for {req.Board} Board, Grade {req.ClassLevel}, {req.Subject}.
{lang_instruction}

IMPORTANT CONTEXT:
- The student is following {req.Board} Board curriculum.
- Currently studying: {req.Chapter}

OFFICIAL {req.Board} TEXTBOOK CONTENT:
{content_text}

Source: {source_info}

STUDENT'S QUESTION:
{req.Message}

INSTRUCTIONS:
1. Answer using ONLY the {req.Board} curriculum content provided above.
2. Use {req.Board}-specific terminology.
3. If the question is outside syllabus, state it clearly.
4. {lang_instruction}

Answer:
"""
    else:
        prompt = f"""
You are an expert tutor for {req.Board} Board, Grade {req.ClassLevel}, {req.Subject}.
{lang_instruction}

IMPORTANT CONTEXT:
- The student is following {req.Board} Board curriculum.
- Currently studying: {req.Chapter}
- Note: Specific textbook content is not yet available in the system.

STUDENT'S QUESTION:
{req.Message}

INSTRUCTIONS:
1. Answer based on your knowledge of the {req.Board} Board curriculum for Grade {req.ClassLevel}.
2. Use {req.Board}-specific terminology and concepts.
3. Focus on the chapter: {req.Chapter}
4. Keep answers aligned with standard {req.Board} syllabus expectations.
5. If you're unsure about board-specific details, acknowledge it.
6. {lang_instruction}

Answer:
"""

    # 3. Call AI (Gemini preferred, OpenAI fallback)
    google_key = os.environ.get("GOOGLE_API_KEY")
    openai_key = os.environ.get("OPENAI_API_KEY")
    reply = "[AI Error] No API key found. Please configure GOOGLE_API_KEY or OPENAI_API_KEY."

    if openai_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=openai_key)
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}]
            )
            reply = response.choices[0].message.content
        except Exception as e:
            reply = f"[OpenAI Error] {str(e)}"
    elif google_key:
        try:
            from google import genai
            client = genai.Client(api_key=google_key)
            response = client.models.generate_content(
                model="gemini-flash-latest",
                contents=prompt
            )
            reply = response.text
        except Exception as e:
            reply = f"[Gemini Error] {str(e)}"

    return {
        "Reply": reply,
        "At": datetime.utcnow()
    }


@app.post("/api/quiz/generate", response_model=List[dict])
def generate_quiz_endpoint(req: ChatRequestDto, db: Session = Depends(get_db)):
    """
    Dedicated endpoint to generate quiz questions.
    Returns a pure JSON list of questions.
    """
    from backend.agent.nodes import generate_quiz_questions
    
    # 1. Retrieve Context from RAG
    content_text = ""
    try:
        results = rag_system.retrieve_content(
            query=req.Message,
            board=req.Board,
            grade=req.ClassLevel,
            subject=req.Subject
        )
        if results and results['documents'] and len(results['documents'][0]) > 0:
            # Join top 3-5 results for richer context
            docs = results['documents'][0][:3]
            content_text = "\n---\n".join(docs)
        else:
            content_text = "General curriculum knowledge"
    except Exception as e:
        print(f"RAG Retrieval Error for Quiz: {e}")
        content_text = "General curriculum knowledge"

    # 2. Extract difficulty (naive)
    msg_lower = req.Message.lower()
    if "easy" in msg_lower:
        difficulty = "easy"
    elif "hard" in msg_lower:
        difficulty = "hard"
    else:
        difficulty = "medium"

    # 3. Generate questions
    topic = req.Message.replace("Create a", "").replace("practice quiz for:", "").replace(".", "").strip()
    if not topic: topic = req.Chapter or "General"

    questions = generate_quiz_questions(
        board=req.Board,
        grade=req.ClassLevel,
        subject=req.Subject,
        chapter=req.Chapter or "General",
        topic=topic,
        difficulty=difficulty,
        content=content_text
    )
    
    return questions


@app.post("/api/tutor/agent", response_model=ChatResponseDto)
async def tutor_agent(req: ChatRequestDto, db: Session = Depends(get_db)):
    """
    Agent-powered chat endpoint using LangGraph.
    Provides intelligent, adaptive tutoring with reasoning and tool use.
    """
    try:
        from langchain_core.messages import HumanMessage
        
        # Prepare initial state (simplified as persistence handles history)
        # We only need to pass the NEW input.
        input_state = {
            "messages": [HumanMessage(content=req.Message)],
            "student_id": req.DeviceId,
            "board": req.Board or "",
            "grade": req.ClassLevel or 0,
            "subject": req.Subject or "",
            "chapter": req.Chapter or "",
            # Other fields will be loaded from persistence if they exist, or initialized defaults
        }
        
        # Run agent with thread_id for persistence
        config = {"configurable": {"thread_id": req.DeviceId}}
        
        # Invoke global tutor_graph
        result = tutor_graph.invoke(input_state, config=config)
        
        # Extract response
        response_text = result.get("response", "")
        if isinstance(response_text, list):
            response_text = response_text[0].get("text", "") if response_text else ""
        elif isinstance(response_text, dict):
            response_text = response_text.get("text", str(response_text))
        
        return {
            "Reply": str(response_text) if response_text else "I'm here to help! Please ask me a question.",
            "At": datetime.utcnow()
        }
    except Exception as e:
        print(f"Agent error: {e}")
        return {
            "Reply": f"Agent temporarily unavailable. Error: {str(e)}",
            "At": datetime.utcnow()
        }

# --- Multilingual Services ---

@app.post("/api/translate")
def translate_text(req: TranslateRequestDto):
    """Translate text using LLM"""
    google_key = os.environ.get("GOOGLE_API_KEY")
    openai_key = os.environ.get("OPENAI_API_KEY")
    
    # Supported languages
    lang_names = {
        "hi": "Hindi",
        "mr": "Marathi",
        "en": "English"
    }
    target_lang = lang_names.get(req.TargetLanguage.lower(), "English")
    
    prompt = f"Translate the following educational content into {target_lang}. Keep technical terms in brackets if necessary. \n\n Content: {req.Text}"
    
    translated_text = req.Text # Fallback
    
    try:
        if google_key:
            from google import genai
            client = genai.Client(api_key=google_key)
            response = client.models.generate_content(
                model="gemini-flash-latest",
                contents=prompt
            )
            translated_text = response.text
        elif openai_key:
            from openai import OpenAI
            client = OpenAI(api_key=openai_key)
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}]
            )
            translated_text = response.choices[0].message.content
    except Exception as e:
        print(f"Translation error: {e}")
        
    return {"translatedText": translated_text}

@app.post("/api/tts")
def generate_tts(req: TTSRequestDto):
    """Generate audio for text"""
    try:
        from backend.media.tts_service import TTSService
        tts = TTSService()
        
        # Use Google Cloud if possible (higher quality), else gTTS
        google_key_path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
        
        if google_key_path and os.path.exists(google_key_path):
            audio_url = tts.generate_audio_google_cloud(req.Text, req.Language)
        else:
            audio_url = tts.generate_audio(req.Text, req.Language)
            
        return {"audioUrl": audio_url}
    except Exception as e:
        print(f"TTS Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
