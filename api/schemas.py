from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    telegram_id: str
    username: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    telegram_id: str
    username: Optional[str]
    plan_type: str
    subscription_end: Optional[datetime]
    daily_ai_queries: int
    daily_tests_taken: int
    created_at: datetime

    class Config:
        from_attributes = True

class PaymentCreate(BaseModel):
    user_id: int
    amount: str
    method: str
    transaction_id: str

class PaymentResponse(BaseModel):
    id: int
    user_id: int
    amount: str
    method: str
    status: str
    transaction_id: str
    created_at: datetime

    class Config:
        from_attributes = True

class UpgradeRequest(BaseModel):
    telegram_id: str
    payment_method: str

class LessonResponse(BaseModel):
    id: int
    title: str
    category: str
    content: str
    is_pro_only: bool
    
    class Config:
        from_attributes = True