from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, Date, JSON
from sqlalchemy.sql import func
from ..database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    user_type = Column(String, nullable=False)  # "talent" or "employee"
    email = Column(String, unique=True, index=True, nullable=False)
    mobile_number = Column(String, unique=True, index=True, nullable=True)
    password_hash = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class TalentProfile(Base):
    __tablename__ = "talent_profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)  # Foreign key to users table
    
    # Personal & Credentials
    full_name = Column(String, nullable=False)
    date_of_birth = Column(Date, nullable=True)
    
    # Professional Overview
    about_me = Column(Text, nullable=True)
    profile_picture = Column(String, nullable=True)  # File path
    ideal_job_industry = Column(String, nullable=True)
    ideal_job_title = Column(String, nullable=True)
    experience_level = Column(String, nullable=True)
    contract_type = Column(String, nullable=True)
    skills = Column(JSON, nullable=True)  # Array of skills
    interview_availability = Column(JSON, nullable=True)  # Time slots
    
    # Portfolio Section
    portfolio_link = Column(String, nullable=True)
    portfolio_file = Column(String, nullable=True)  # File path
    
    # Professional Network
    network_contacts = Column(JSON, nullable=True)  # Array of contacts
    
    # Personal CV Resume
    cv_file = Column(String, nullable=True)  # File path
    
    # AI Recruitment Assessment
    ai_assessment_enabled = Column(Boolean, default=False)
    openai_enabled = Column(Boolean, default=False)
    ai_assistant_enabled = Column(Boolean, default=False)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class EmployeeProfile(Base):
    __tablename__ = "employee_profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)  # Foreign key to users table
    company_name = Column(String, nullable=True)
    position = Column(String, nullable=True)
    full_name = Column(String, nullable=False)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
