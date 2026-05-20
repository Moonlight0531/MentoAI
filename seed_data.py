from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models
from app.core.auth import get_password_hash

def seed():
    db = SessionLocal()
    # Create tables
    models.Base.metadata.create_all(bind=engine)

    # Check if users already exist
    if db.query(models.User).filter(models.User.email == "mentor@mentoai.com").first():
        print("Users already seeded.")
        return

    # Create Mentor
    mentor = models.User(
        name="Dr. Smith",
        email="mentor@mentoai.com",
        password_hash=get_password_hash("password123"),
        role="mentor"
    )
    db.add(mentor)

    # Create Student
    student = models.User(
        name="John Doe",
        email="student@mentoai.com",
        password_hash=get_password_hash("password123"),
        role="student"
    )
    db.add(student)

    db.commit()
    print("Seeded mentor: mentor@mentoai.com / password123")
    print("Seeded student: student@mentoai.com / password123")
    db.close()

if __name__ == "__main__":
    seed()
