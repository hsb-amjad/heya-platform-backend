"""
Script to create test users in the database for testing login functionality.
Run this script to add dummy users that you can use to test the login system.
"""

import sys
import os
from datetime import date

# Add the app directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models.user import User, TalentProfile, EmployeeProfile, Base
from app.core.security import get_password_hash

def create_test_users():
    """Create test users for login testing."""
    
    # Create all tables
    Base.metadata.create_all(bind=engine)
    
    # Get database session
    db: Session = SessionLocal()
    
    try:
        print("🚀 Creating test users for HEYA platform...")
        
        # Test Talent User 1
        talent_email = "talent@test.com"
        existing_talent = db.query(User).filter(User.email == talent_email).first()
        
        if not existing_talent:
            # Create talent user
            talent_user = User(
                email=talent_email,
                mobile_number="+1234567890",
                password_hash=get_password_hash("password123"),
                user_type="talent",
                is_active=True
            )
            db.add(talent_user)
            db.commit()
            db.refresh(talent_user)
            
            # Create talent profile
            talent_profile = TalentProfile(
                user_id=talent_user.id,
                full_name="John Doe",
                date_of_birth=date(1995, 5, 15),
                about_me="Experienced software developer with expertise in full-stack development.",
                ideal_job_industry="Technology",
                ideal_job_title="Senior Software Engineer",
                experience_level="senior",
                contract_type="full-time",
                skills=["JavaScript", "Python", "React", "Node.js", "PostgreSQL"],
                interview_availability={
                    "time_slot": "9 AM - 5 PM",
                    "days": ["Mon", "Tue", "Wed", "Thu", "Fri"]
                },
                portfolio_link="https://johndoe.dev",
                network_contacts=[
                    {
                        "full_name": "Jane Smith",
                        "email": "jane@company.com",
                        "position": "Manager"
                    }
                ],
                ai_assistant_enabled=True,
                openai_enabled=True
            )
            db.add(talent_profile)
            db.commit()
            
            print(f"✅ Created talent user: {talent_email}")
        else:
            print(f"⚠️  Talent user already exists: {talent_email}")
        
        # Test Talent User 2
        talent2_email = "sarah@test.com"
        existing_talent2 = db.query(User).filter(User.email == talent2_email).first()
        
        if not existing_talent2:
            # Create second talent user
            talent2_user = User(
                email=talent2_email,
                mobile_number="+1987654321",
                password_hash=get_password_hash("test123"),
                user_type="talent",
                is_active=True
            )
            db.add(talent2_user)
            db.commit()
            db.refresh(talent2_user)
            
            # Create talent profile
            talent2_profile = TalentProfile(
                user_id=talent2_user.id,
                full_name="Sarah Wilson",
                date_of_birth=date(1992, 8, 22),
                about_me="Creative UI/UX designer with 5+ years of experience.",
                ideal_job_industry="Design",
                ideal_job_title="Senior UI/UX Designer",
                experience_level="mid",
                contract_type="full-time",
                skills=["Figma", "Adobe XD", "Sketch", "Prototyping", "User Research"],
                interview_availability={
                    "time_slot": "10 AM - 6 PM",
                    "days": ["Mon", "Wed", "Fri"]
                },
                portfolio_link="https://sarahwilson.design",
                ai_assistant_enabled=False,
                openai_enabled=False
            )
            db.add(talent2_profile)
            db.commit()
            
            print(f"✅ Created talent user: {talent2_email}")
        else:
            print(f"⚠️  Talent user already exists: {talent2_email}")
        
        # Test Employee/Employer User
        employer_email = "employer@test.com"
        existing_employer = db.query(User).filter(User.email == employer_email).first()
        
        if not existing_employer:
            # Create employer user
            employer_user = User(
                email=employer_email,
                mobile_number="+1555123456",
                password_hash=get_password_hash("employer123"),
                user_type="employee",
                is_active=True
            )
            db.add(employer_user)
            db.commit()
            db.refresh(employer_user)
            
            # Create employee profile
            employer_profile = EmployeeProfile(
                user_id=employer_user.id,
                full_name="Mike Johnson",
                company_name="TechCorp Inc.",
                position="HR Manager"
            )
            db.add(employer_profile)
            db.commit()
            
            print(f"✅ Created employer user: {employer_email}")
        else:
            print(f"⚠️  Employer user already exists: {employer_email}")
        
        print("\n🎉 Test users created successfully!")
        print("\n📋 TEST CREDENTIALS:")
        print("=" * 50)
        print("🎯 TALENT USERS:")
        print("   Email: talent@test.com")
        print("   Password: password123")
        print("   Type: talent")
        print()
        print("   Email: sarah@test.com") 
        print("   Password: test123")
        print("   Type: talent")
        print()
        print("🏢 EMPLOYER USER:")
        print("   Email: employer@test.com")
        print("   Password: employer123")
        print("   Type: employee")
        print("=" * 50)
        print("\n💡 You can now test login with these credentials!")
        print("🚀 Make sure both servers are running:")
        print("   Backend: uvicorn app.main:app --reload")
        print("   Frontend: npm run dev")
        
    except Exception as e:
        print(f"❌ Error creating test users: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_test_users()
