from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class Board(Base):
    __tablename__ = "Boards"
    Id = Column(String, primary_key=True)
    Name = Column(String, nullable=False)
    Country = Column(String, default="India")
    Website = Column(String, default="")

class SyllabusEntry(Base):
    __tablename__ = "Syllabus"
    Id = Column(Integer, primary_key=True, autoincrement=True)
    BoardId = Column(String, nullable=False)
    Grade = Column(Integer, nullable=False)
    Subject = Column(String, nullable=False)
    UnitNumber = Column(Integer, nullable=False)
    UnitName = Column(String, nullable=False)
    ChapterNumber = Column(Integer, nullable=False)
    ChapterName = Column(String, nullable=False)
    TextbookName = Column(String, nullable=False)
    Weightage = Column(String, default="")

class Topic(Base):
    __tablename__ = "Topics"
    Id = Column(Integer, primary_key=True, autoincrement=True)
    SyllabusEntryId = Column(Integer, nullable=False)
    Name = Column(String, nullable=False)
    Order = Column(Integer, nullable=False)
    EstimatedHours = Column(Integer, default=1)
    Difficulty = Column(String, default="medium")
    PrerequisitesJson = Column(String, default="[]")

class Content(Base):
    __tablename__ = "Content"
    Id = Column(String, primary_key=True)
    TopicId = Column(Integer, nullable=False)
    ContentType = Column(String, default="textbook")
    ContentText = Column(Text, nullable=False)
    PageNumber = Column(Integer, default=0)
    HasDiagrams = Column(Boolean, default=False)
    SourceFile = Column(String, default="")
    Language = Column(String, default="English")

class StudentProfile(Base):
    __tablename__ = "Profiles"
    Id = Column(Integer, primary_key=True, autoincrement=True)
    DeviceId = Column(String, index=True)
    Email = Column(String, unique=True, nullable=True)
    Pin = Column(String, nullable=True)
    Board = Column(String, default="")
    ClassLevel = Column(Integer, default=0)
    Subject = Column(String, default="")
    Chapter = Column(String, default="")
    SelectedSubjectsJson = Column(String, default="[]")
    UpdatedAt = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class ProgressSnapshot(Base):
    __tablename__ = "Progress"
    Id = Column(Integer, primary_key=True, autoincrement=True)
    DeviceId = Column(String, index=True)
    StudentId = Column(Integer, ForeignKey("Profiles.Id"), nullable=True)
    QuestionsAsked = Column(Integer, default=0)
    ChaptersVisitedJson = Column(String, default="[]")
    LastActivityLabel = Column(String, default="")
    UpdatedAt = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
