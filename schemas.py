from pydantic import BaseModel, EmailStr


class UserSignup(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class EmotionRequest(BaseModel):
    text: str


class JournalCreate(BaseModel):
    title: str
    content: str


class JournalUpdate(BaseModel):
    title: str
    content: str    