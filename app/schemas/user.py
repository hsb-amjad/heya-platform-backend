from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict, Any
from datetime import date, datetime

# Base schemas
class UserBase(BaseModel):
    email: EmailStr
    mobile_number: Optional[str] = None
    user_type: str  # "talent" or "employee"

class UserCreate(UserBase):
    password: str

class UserLogin(BaseModel):
    email_or_mobile: str
    password: str
    user_type: str

class User(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

# Talent Profile schemas
class TalentProfileBase(BaseModel):
    full_name: str
    date_of_birth: Optional[date] = None
    about_me: Optional[str] = None
    profile_picture: Optional[str] = None
    ideal_job_industry: Optional[str] = None
    ideal_job_title: Optional[str] = None
    experience_level: Optional[str] = None
    contract_type: Optional[str] = None
    skills: Optional[List[str]] = None
    interview_availability: Optional[Dict[str, Any]] = None
    portfolio_link: Optional[str] = None
    portfolio_file: Optional[str] = None
    network_contacts: Optional[List[Dict[str, str]]] = None
    cv_file: Optional[str] = None
    ai_assessment_enabled: Optional[bool] = False
    openai_enabled: Optional[bool] = False
    ai_assistant_enabled: Optional[bool] = False

class TalentProfileCreate(TalentProfileBase):
    pass

class TalentProfileUpdate(BaseModel):
    full_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    about_me: Optional[str] = None
    profile_picture: Optional[str] = None
    ideal_job_industry: Optional[str] = None
    ideal_job_title: Optional[str] = None
    experience_level: Optional[str] = None
    contract_type: Optional[str] = None
    skills: Optional[List[str]] = None
    interview_availability: Optional[Dict[str, Any]] = None
    portfolio_link: Optional[str] = None
    portfolio_file: Optional[str] = None
    network_contacts: Optional[List[Dict[str, str]]] = None
    cv_file: Optional[str] = None
    ai_assessment_enabled: Optional[bool] = None
    openai_enabled: Optional[bool] = None
    ai_assistant_enabled: Optional[bool] = None

class TalentProfile(TalentProfileBase):
    id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Employee Profile schemas
class EmployeeProfileBase(BaseModel):
    full_name: str
    company_name: Optional[str] = None
    position: Optional[str] = None

class EmployeeProfileCreate(EmployeeProfileBase):
    pass

class EmployeeProfile(EmployeeProfileBase):
    id: int
    user_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

# Multi-step signup schemas
class SignupStep1(BaseModel):
    # Personal & Credentials
    full_name: str
    date_of_birth: Optional[date] = None
    email: EmailStr
    password: str
    mobile_number: Optional[str] = None

class SignupStep2(BaseModel):
    # Professional Overview
    about_me: Optional[str] = None
    profile_picture: Optional[str] = None
    ideal_job_industry: Optional[str] = None
    ideal_job_title: Optional[str] = None
    experience_level: Optional[str] = None
    contract_type: Optional[str] = None
    skills: Optional[List[str]] = None
    interview_availability: Optional[Dict[str, Any]] = None

class SignupStep3(BaseModel):
    # Portfolio Section
    portfolio_link: Optional[str] = None

class SignupStep4(BaseModel):
    # Professional Network
    network_contacts: Optional[List[Dict[str, str]]] = None

class SignupStep5(BaseModel):
    # Personal CV Resume
    cv_file: Optional[str] = None

class SignupStep6(BaseModel):
    # AI Recruitment Assessment
    ai_assessment_enabled: Optional[bool] = False
    openai_enabled: Optional[bool] = False
    ai_assistant_enabled: Optional[bool] = False

# Token schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None
