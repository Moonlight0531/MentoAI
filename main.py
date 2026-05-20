from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .app import models, database, core
from .app.database import engine, get_db
from .app.core.auth import get_current_user, get_current_mentor, create_access_token, get_password_hash, verify_password
from .app.services.email_service import email_service
from .app.services.risk_service import risk_service, STUDENT_FEATURES, MENTOR_FEATURES
from .app.services.rag_service import rag_service
from pydantic import BaseModel
from typing import List, Optional
import datetime

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="MentoAI API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Schemas ---
class UserRegister(BaseModel):
    name: str
    email: str
    password: str
    role: str # 'student' or 'mentor'

class Token(BaseModel):
    access_token: str
    token_type: str
    role: str
    name: str

class StudentResponseIn(BaseModel):
    anxiety: float
    overwhelm: float
    social_anxiety: float
    life_balance: float
    motivation: float
    confidence_life: float
    procrastination: float
    academic_confidence: float
    social_behavior: float
    support_system: float

class MentorResponseIn(BaseModel):
    student_id: int
    coursework_struggle: float
    withdrawn: float
    reduced_communication: float
    stress_irritation: float
    anxiety: float
    initiation: float
    participation_balance: float
    deadline_extensions: float
    work_consistency: float
    enthusiasm: float
    confidence: float

# --- Auth Routes ---

@app.post("/register", response_model=Token)
def register(user: UserRegister, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_pwd = get_password_hash(user.password)
    new_user = models.User(name=user.name, email=user.email, password_hash=hashed_pwd, role=user.role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    access_token = create_access_token(data={"sub": new_user.email})
    return {"access_token": access_token, "token_type": "bearer", "role": new_user.role, "name": new_user.name}

@app.post("/token", response_model=Token)
def login(form_data: any = Depends(database.SessionLocal), db: Session = Depends(get_db)):
    # Simple JSON login for now instead of standard OAuth2 form to keep it JS friendly
    # In practice, use OAuth2PasswordRequestForm
    pass

@app.post("/login", response_model=Token)
def login_json(credentials: dict, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == credentials.get("email")).first()
    if not user or not verify_password(credentials.get("password"), user.password_hash):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer", "role": user.role, "name": user.name}

# --- Functional Routes ---

@app.post("/student-response")
def submit_student_response(resp: StudentResponseIn, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    new_resp = models.StudentResponse(student_id=current_user.id, **resp.dict())
    db.add(new_resp)
    db.commit()
    return {"message": "Response submitted"}

@app.post("/mentor-response")
def submit_mentor_response(resp: MentorResponseIn, current_user: models.User = Depends(get_current_mentor), db: Session = Depends(get_db)):
    new_resp = models.MentorResponse(mentor_id=current_user.id, **resp.dict())
    db.add(new_resp)
    db.commit()
    return {"message": "Mentor feedback submitted"}

@app.get("/compute-risk/{student_id}")
def get_risk(student_id: int, current_user: models.User = Depends(get_current_mentor), db: Session = Depends(get_db)):
    student_resp = db.query(models.StudentResponse).filter(models.StudentResponse.student_id == student_id).order_by(models.StudentResponse.timestamp.desc()).first()
    if not student_resp:
        raise HTTPException(status_code=404, detail="No student data found")
        
    mentor_resp = db.query(models.MentorResponse).filter(models.MentorResponse.student_id == student_id).order_by(models.MentorResponse.timestamp.desc()).first()
    
    # Logic for scores
    s_feat = {f: getattr(student_resp, f) for f in STUDENT_FEATURES}
    s_score = risk_service.compute_student_score(s_feat)
    
    m_score = None
    status_val = "partial"
    m_feat = None
    if mentor_resp:
        m_feat = {f: getattr(mentor_resp, f) for f in MENTOR_FEATURES}
        m_score = risk_service.compute_mentor_score(m_feat)
        final_score = 0.6 * s_score + 0.4 * m_score
        status_val = "complete"
    else:
        final_score = s_score
        
    risk_level = risk_service.get_risk_level(final_score)
    top_factors = risk_service.get_top_factors(s_feat, m_feat)
    recs = rag_service.get_recommendations(final_score, risk_level, top_factors)
    
    # Save results
    rs = models.RiskScore(
        student_id=student_id,
        student_score=s_score,
        mentor_score=m_score,
        final_score=final_score,
        risk_level=risk_level,
        status=status_val,
        top_factors=top_factors,
        recommendations=recs
    )
    db.add(rs)
    db.commit()
    
    return rs

@app.get("/risk-history/{student_id}")
def get_risk_history(student_id: int, current_user: models.User = Depends(get_current_mentor), db: Session = Depends(get_db)):
    return db.query(models.RiskScore).filter(models.RiskScore.student_id == student_id).order_by(models.RiskScore.timestamp.asc()).all()

@app.post("/send-email")
def send_email(payload: dict, current_user: models.User = Depends(get_current_mentor), db: Session = Depends(get_db)):
    student_id = payload.get("student_id")
    student = db.query(models.User).filter(models.User.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    risk_data = db.query(models.RiskScore).filter(models.RiskScore.student_id == student_id).order_by(models.RiskScore.timestamp.desc()).first()
    
    success = email_service.send_support_email(
        to_email=student.email,
        student_name=student.name,
        risk_level=risk_data.risk_level if risk_data else "Unknown",
        suggestions=risk_data.recommendations if risk_data else ["Please meet with your mentor."]
    )
    return {"message": "Email sent" if success else "Failed to send email"}

@app.get("/students")
def list_students(current_user: models.User = Depends(get_current_mentor), db: Session = Depends(get_db)):
    # Returns all users with role 'student' and their latest risk status
    students = db.query(models.User).filter(models.User.role == "student").all()
    results = []
    for s in students:
        latest_risk = db.query(models.RiskScore).filter(models.RiskScore.student_id == s.id).order_by(models.RiskScore.timestamp.desc()).first()
        results.append({
            "id": s.id,
            "name": s.name,
            "email": s.email,
            "latest_risk": latest_risk.risk_level if latest_risk else "Unknown",
            "latest_score": latest_risk.final_score if latest_risk else 0
        })
    return results
