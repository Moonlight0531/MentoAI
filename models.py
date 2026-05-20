from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from .database import Base
import datetime

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String)
    role = Column(String) # 'student' or 'mentor'

class StudentResponse(Base):
    __tablename__ = "student_responses"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    
    # Features from project_final.py
    anxiety = Column(Float)
    overwhelm = Column(Float)
    social_anxiety = Column(Float)
    life_balance = Column(Float)
    motivation = Column(Float)
    confidence_life = Column(Float)
    procrastination = Column(Float)
    academic_confidence = Column(Float)
    social_behavior = Column(Float)
    support_system = Column(Float)
    
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class MentorResponse(Base):
    __tablename__ = "mentor_responses"
    id = Column(Integer, primary_key=True, index=True)
    mentor_id = Column(Integer, ForeignKey("users.id"))
    student_id = Column(Integer, ForeignKey("users.id"))
    
    # Features from project_final.py
    coursework_struggle = Column(Float)
    withdrawn = Column(Float)
    reduced_communication = Column(Float)
    stress_irritation = Column(Float)
    anxiety = Column(Float)
    initiation = Column(Float)
    participation_balance = Column(Float)
    deadline_extensions = Column(Float)
    work_consistency = Column(Float)
    enthusiasm = Column(Float)
    confidence = Column(Float)
    
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class RiskScore(Base):
    __tablename__ = "risk_scores"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    student_score = Column(Float)
    mentor_score = Column(Float, nullable=True)
    final_score = Column(Float)
    risk_level = Column(String) # 'Low', 'Medium', 'High'
    status = Column(String) # 'complete', 'partial'
    top_factors = Column(JSON)
    recommendations = Column(JSON)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
