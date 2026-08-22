from backend.core.database import SessionLocal
from backend.modules.academics.models import Course, AcademicRecord
from backend.modules.user_profile.models import User

def seed_db():
    db = SessionLocal()
    
    # Check if courses exist
    if db.query(Course).count() == 0:
        courses = [
            Course(code="CS101", name="Introduction to Computer Science", credits=4, description="Basics of programming and computer science concepts."),
            Course(code="CS201", name="Data Structures and Algorithms", credits=4, description="Advanced data structures and algorithmic complexity."),
            Course(code="CS301", name="Database Management Systems", credits=3, description="Relational databases, SQL, and database design."),
            Course(code="CS401", name="Artificial Intelligence", credits=3, description="Fundamentals of AI, machine learning, and neural networks.")
        ]
        db.add_all(courses)
        db.commit()
        print("Seeded Courses.")
    
    # Check if user exists to add academic records
    user = db.query(User).first()
    if user and db.query(AcademicRecord).filter(AcademicRecord.user_id == user.id).count() == 0:
        records = [
            AcademicRecord(user_id=user.id, semester=1, gpa=3.8, total_credits=20),
            AcademicRecord(user_id=user.id, semester=2, gpa=3.6, total_credits=22),
            AcademicRecord(user_id=user.id, semester=3, gpa=3.9, total_credits=18)
        ]
        db.add_all(records)
        db.commit()
        print(f"Seeded Academic Records for user {user.email}.")
        
    db.close()

if __name__ == "__main__":
    seed_db()
