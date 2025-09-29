from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta
from typing import Optional

from ..database import get_db
from ..models.user import User, TalentProfile, EmployeeProfile
from ..schemas.user import (
    UserCreate, UserLogin, User as UserSchema, Token,
    SignupStep1, SignupStep2, SignupStep3, SignupStep4, SignupStep5, SignupStep6,
    TalentProfile as TalentProfileSchema, EmployeeProfile as EmployeeProfileSchema
)
from ..core.security import (
    verify_password, get_password_hash, create_access_token, verify_token,
    ACCESS_TOKEN_EXPIRE_MINUTES
)

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """Get user by email."""
    return db.query(User).filter(User.email == email).first()

def get_user_by_mobile(db: Session, mobile: str) -> Optional[User]:
    """Get user by mobile number."""
    return db.query(User).filter(User.mobile_number == mobile).first()

def authenticate_user(db: Session, email_or_mobile: str, password: str, user_type: str) -> Optional[User]:
    """Authenticate user by email/mobile and password."""
    # Try email first
    user = get_user_by_email(db, email_or_mobile)
    if not user:
        # Try mobile number
        user = get_user_by_mobile(db, email_or_mobile)
    
    if not user or not verify_password(password, user.password_hash) or user.user_type != user_type:
        return None
    return user

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    """Get current authenticated user."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    email = verify_token(token)
    if email is None:
        raise credentials_exception
    
    user = get_user_by_email(db, email)
    if user is None:
        raise credentials_exception
    
    return user

@router.post("/login")
async def login(login_data: dict, db: Session = Depends(get_db)):
    """Login endpoint."""
    # Extract data from request
    email_or_mobile = login_data.get("email")
    password = login_data.get("password")
    user_type = login_data.get("user_type")
    
    if not email_or_mobile or not password or not user_type:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email, password, and user_type are required"
        )
    
    user = authenticate_user(db, email_or_mobile, password, user_type)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email/mobile or password"
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    
    # Get user profile data
    profile_data = {}
    if user_type == "talent":
        profile = db.query(TalentProfile).filter(TalentProfile.user_id == user.id).first()
        if profile:
            profile_data = {
                "full_name": profile.full_name,
                "skills": profile.skills or [],
                "experience_level": profile.experience_level,
                "about_me": profile.about_me
            }
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "email": user.email,
            "user_type": user.user_type,
            **profile_data
        },
        "user_type": user.user_type,
        "message": "Login successful"
    }

@router.post("/signup/step1")
async def signup_step1(signup_data: SignupStep1, db: Session = Depends(get_db)):
    """First step of talent signup - Personal & Credentials."""
    # Check if user already exists
    existing_user = get_user_by_email(db, signup_data.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    if signup_data.mobile_number:
        existing_mobile = get_user_by_mobile(db, signup_data.mobile_number)
        if existing_mobile:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Mobile number already registered"
            )
    
    # Create user
    hashed_password = get_password_hash(signup_data.password)
    db_user = User(
        email=signup_data.email,
        mobile_number=signup_data.mobile_number,
        password_hash=hashed_password,
        user_type="talent"
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    # Create talent profile
    db_profile = TalentProfile(
        user_id=db_user.id,
        full_name=signup_data.full_name,
        date_of_birth=signup_data.date_of_birth
    )
    db.add(db_profile)
    db.commit()
    db.refresh(db_profile)
    
    # Create access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": db_user.email}, expires_delta=access_token_expires
    )
    
    return {
        "message": "Step 1 completed successfully",
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": db_user.id
    }

@router.put("/signup/step2")
async def signup_step2(
    signup_data: SignupStep2, 
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Second step of talent signup - Professional Overview."""
    profile = db.query(TalentProfile).filter(TalentProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    # Update profile with step 2 data
    profile.about_me = signup_data.about_me
    profile.profile_picture = signup_data.profile_picture
    profile.ideal_job_industry = signup_data.ideal_job_industry
    profile.ideal_job_title = signup_data.ideal_job_title
    profile.experience_level = signup_data.experience_level
    profile.contract_type = signup_data.contract_type
    profile.skills = signup_data.skills
    profile.interview_availability = signup_data.interview_availability
    
    db.commit()
    return {"message": "Step 2 completed successfully"}

@router.put("/signup/step3")
async def signup_step3(
    signup_data: SignupStep3,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Third step of talent signup - Portfolio Section."""
    profile = db.query(TalentProfile).filter(TalentProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    profile.portfolio_link = signup_data.portfolio_link
    db.commit()
    return {"message": "Step 3 completed successfully"}

@router.put("/signup/step4")
async def signup_step4(
    signup_data: SignupStep4,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Fourth step of talent signup - Professional Network."""
    profile = db.query(TalentProfile).filter(TalentProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    profile.network_contacts = signup_data.network_contacts
    db.commit()
    return {"message": "Step 4 completed successfully"}

@router.put("/signup/step5")
async def signup_step5(
    signup_data: SignupStep5,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Fifth step of talent signup - Personal CV Resume."""
    profile = db.query(TalentProfile).filter(TalentProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    profile.cv_file = signup_data.cv_file
    db.commit()
    return {"message": "Step 5 completed successfully"}

@router.put("/signup/step6")
async def signup_step6(
    signup_data: SignupStep6,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Sixth step of talent signup - AI Recruitment Assessment."""
    profile = db.query(TalentProfile).filter(TalentProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    profile.ai_assessment_enabled = signup_data.ai_assessment_enabled
    profile.openai_enabled = signup_data.openai_enabled
    profile.ai_assistant_enabled = signup_data.ai_assistant_enabled
    
    db.commit()
    return {"message": "Signup completed successfully!"}

@router.get("/me", response_model=UserSchema)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """Get current user information."""
    return current_user

@router.get("/profile/talent", response_model=TalentProfileSchema)
async def get_talent_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get talent profile."""
    if current_user.user_type != "talent":
        raise HTTPException(status_code=403, detail="Access denied")
    
    profile = db.query(TalentProfile).filter(TalentProfile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    
    return profile
