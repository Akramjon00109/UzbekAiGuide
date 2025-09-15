from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import database, schemas, crud
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Uzbek AI Guide API", version="1.0.0")

# Enable CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact domains
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    db = next(database.get_db())
    crud.init_sample_lessons(db)

@app.get("/")
async def root():
    return {"message": "Uzbek AI Guide API", "version": "1.0.0", "status": "active"}

@app.post("/api/auth/register", response_model=schemas.UserResponse)
def register_user(user: schemas.UserCreate, db: Session = Depends(database.get_db)):
    # Check if user already exists
    db_user = crud.get_user_by_telegram_id(db, user.telegram_id)
    if db_user:
        return db_user
    
    # Create new user
    return crud.create_user(db, user)

@app.get("/api/user/{telegram_id}", response_model=schemas.UserResponse)
def get_user(telegram_id: str, db: Session = Depends(database.get_db)):
    user = crud.get_user_by_telegram_id(db, telegram_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Reset daily limits if it's a new day
    crud.reset_daily_limits(db, user.id)
    db.refresh(user)
    
    return user

@app.post("/api/upgrade")
def upgrade_user(request: schemas.UpgradeRequest, db: Session = Depends(database.get_db)):
    user = crud.get_user_by_telegram_id(db, request.telegram_id)
    
    # Auto-register user if they don't exist
    if not user:
        user_create = schemas.UserCreate(
            telegram_id=request.telegram_id,
            username=f"User_{request.telegram_id[:8]}"
        )
        user = crud.create_user(db, user_create)
    
    # For MVP, we'll just upgrade the user immediately (fake payment)
    upgraded_user = crud.upgrade_user_to_pro(db, request.telegram_id)
    
    # Create payment record with completed status
    payment = schemas.PaymentCreate(
        user_id=user.id,
        amount="5000",  # 5000 UZS
        method=request.payment_method,
        transaction_id=f"fake_{request.payment_method}_{datetime.now().timestamp()}"
    )
    completed_payment = crud.create_payment(db, payment)
    crud.complete_payment(db, completed_payment.id)
    
    return {
        "message": "To'lov muvaffaqiyatli! Siz PRO foydalanuvchisiz!",
        "user": upgraded_user,
        "success": True
    }

@app.get("/api/lessons")
def get_lessons(telegram_id: str = None, db: Session = Depends(database.get_db)):
    if telegram_id:
        user = crud.get_user_by_telegram_id(db, telegram_id)
        if user and user.plan_type == "pro":
            return {"lessons": crud.get_lessons(db), "user_plan": "pro"}
        else:
            return {"lessons": crud.get_free_lessons(db), "user_plan": "free"}
    
    return {"lessons": crud.get_free_lessons(db), "user_plan": "guest"}

@app.post("/api/ai-query")
def make_ai_query(telegram_id: str, query: str, db: Session = Depends(database.get_db)):
    user = crud.get_user_by_telegram_id(db, telegram_id)
    if not user:
        # Auto-register user
        user_create = schemas.UserCreate(
            telegram_id=telegram_id,
            username=f"User_{telegram_id[:8]}"
        )
        user = crud.create_user(db, user_create)
    
    # Reset daily limits
    crud.reset_daily_limits(db, user.id)
    db.refresh(user)
    
    # Check limits for free users
    if user.plan_type == "free" and user.daily_ai_queries >= 3:
        raise HTTPException(
            status_code=429, 
            detail="Siz chegarangizni o'tib ketdingiz. PRO obunaga o'ting!"
        )
    
    # Increment counter
    crud.increment_ai_query(db, user.id)
    
    # Simple AI response (in production, integrate with HuggingFace or OpenAI)
    response = f"Bu sizning so'rovingiz uchun javob: {query}. AI Guide sizga yordam bermoqda!"
    
    return {
        "response": response,
        "remaining_queries": 3 - user.daily_ai_queries if user.plan_type == "free" else "unlimited"
    }

@app.post("/api/test")
def take_test(telegram_id: str, test_type: str = "general", db: Session = Depends(database.get_db)):
    user = crud.get_user_by_telegram_id(db, telegram_id)
    if not user:
        # Auto-register user
        user_create = schemas.UserCreate(
            telegram_id=telegram_id,
            username=f"User_{telegram_id[:8]}"
        )
        user = crud.create_user(db, user_create)
    
    # Reset daily limits
    crud.reset_daily_limits(db, user.id)
    db.refresh(user)
    
    # Check limits for free users
    if user.plan_type == "free" and user.daily_tests_taken >= 1:
        raise HTTPException(
            status_code=429, 
            detail="Siz kunlik test chegarangizni o'tib ketdingiz. PRO obunaga o'ting!"
        )
    
    # Increment test counter
    crud.increment_test_taken(db, user.id)
    
    # Mock test questions (in production, this would be real test data)
    mock_questions = [
        {
            "id": 1,
            "question": "Python tilida o'zgaruvchilarni qanday e'lon qilasiz?",
            "options": ["var x = 5", "x = 5", "let x = 5", "int x = 5"],
            "correct": 1
        },
        {
            "id": 2,
            "question": "Machine Learning nima?",
            "options": ["Sun'iy intellekt", "Kompyuter dasturlash", "Ma'lumotlardan o'rganish", "Internet"],
            "correct": 2
        }
    ]
    
    return {
        "test_type": test_type,
        "questions": mock_questions,
        "remaining_tests": 1 - user.daily_tests_taken if user.plan_type == "free" else "unlimited",
        "max_attempts": 1 if user.plan_type == "free" else "unlimited"
    }

@app.post("/api/payment/webhook")
def payment_webhook(transaction_id: str, status: str):
    # In production, verify the webhook signature
    # For now, just return success
    return {"received": True, "transaction_id": transaction_id, "status": status}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)