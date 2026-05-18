from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    email: EmailStr
    full_name: str = Field(min_length=2, max_length=120)
    password: str = Field(min_length=8, max_length=128)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserRead(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    created_at: datetime

    model_config = {"from_attributes": True}


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserRead


class AnalysisResult(BaseModel):
    id: int
    resume_filename: str
    target_role: str
    score: int
    matched_skills: list[str]
    missing_skills: list[str]
    suggestions: list[str]
    interview_questions: list[str]
    feedback: str
    created_at: datetime


class AnalysisListItem(BaseModel):
    id: int
    resume_filename: str
    target_role: str
    score: int
    missing_skills: list[str]
    created_at: datetime
