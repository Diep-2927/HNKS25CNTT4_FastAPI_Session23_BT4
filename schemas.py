from pydantic import BaseModel

class TokenData(BaseModel):
    user_id: int
    role: str

class ExamCreate(BaseModel):
    title: str