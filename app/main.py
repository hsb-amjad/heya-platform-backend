# backend/app/main.py
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .api import auth

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="HEYA - Talent Recruitment Platform",
    description="A comprehensive talent recruitment platform with multi-step signup and AI assessment",
    version="1.0.0"
)

ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000")
origins = [o.strip() for o in ALLOWED_ORIGINS.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["authentication"])

@app.get("/")
async def root():
    return {"message": "Welcome to HEYA - Talent Recruitment Platform API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "API is running successfully"}
