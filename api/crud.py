from sqlalchemy.orm import Session
import database, schemas
from datetime import datetime, timedelta
import uuid

def get_user_by_telegram_id(db: Session, telegram_id: str):
    return db.query(database.User).filter(database.User.telegram_id == telegram_id).first()

def create_user(db: Session, user: schemas.UserCreate):
    db_user = database.User(
        telegram_id=user.telegram_id,
        username=user.username
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def upgrade_user_to_pro(db: Session, telegram_id: str):
    user = get_user_by_telegram_id(db, telegram_id)
    if user:
        user.plan_type = "pro"
        user.subscription_end = datetime.utcnow() + timedelta(days=30)
        db.commit()
        db.refresh(user)
    return user

def reset_daily_limits(db: Session, user_id: int):
    user = db.query(database.User).filter(database.User.id == user_id).first()
    if user:
        today = datetime.utcnow().date()
        if user.last_reset_date.date() < today:
            user.daily_ai_queries = 0
            user.daily_tests_taken = 0
            user.last_reset_date = datetime.utcnow()
            db.commit()
            db.refresh(user)
    return user

def increment_ai_query(db: Session, user_id: int):
    user = db.query(database.User).filter(database.User.id == user_id).first()
    if user:
        reset_daily_limits(db, user_id)
        user.daily_ai_queries += 1
        db.commit()
        db.refresh(user)
    return user

def increment_test_taken(db: Session, user_id: int):
    user = db.query(database.User).filter(database.User.id == user_id).first()
    if user:
        reset_daily_limits(db, user_id)
        user.daily_tests_taken += 1
        db.commit()
        db.refresh(user)
    return user

def create_payment(db: Session, payment: schemas.PaymentCreate):
    db_payment = database.Payment(
        user_id=payment.user_id,
        amount=payment.amount,
        method=payment.method,
        transaction_id=payment.transaction_id or str(uuid.uuid4())
    )
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment

def complete_payment(db: Session, payment_id: int):
    payment = db.query(database.Payment).filter(database.Payment.id == payment_id).first()
    if payment:
        payment.status = "completed"
        payment.paid_at = datetime.utcnow()
        db.commit()
        db.refresh(payment)
    return payment

def get_lessons(db: Session, skip: int = 0, limit: int = 100):
    return db.query(database.Lesson).offset(skip).limit(limit).all()

def get_pro_lessons(db: Session, skip: int = 0, limit: int = 100):
    return db.query(database.Lesson).filter(database.Lesson.is_pro_only == True).offset(skip).limit(limit).all()

def get_free_lessons(db: Session, skip: int = 0, limit: int = 100):
    return db.query(database.Lesson).filter(database.Lesson.is_pro_only == False).offset(skip).limit(limit).all()

# Initialize some sample lessons
def init_sample_lessons(db: Session):
    if db.query(database.Lesson).count() == 0:
        lessons = [
            database.Lesson(
                title="Python dasturlash asoslari", 
                category="Dasturlash", 
                content="Python tilining asosiy tushunchalari va sintaksisi.", 
                is_pro_only=False
            ),
            database.Lesson(
                title="AI va Machine Learning kirish", 
                category="AI", 
                content="Sun'iy intellekt va mashinani o'rganish asoslari.", 
                is_pro_only=False
            ),
            database.Lesson(
                title="Web scraping bilan ma'lumot yig'ish", 
                category="Dasturlash", 
                content="Python yordamida veb-saytlardan ma'lumot olish.", 
                is_pro_only=True
            ),
            database.Lesson(
                title="Telegram bot yaratish", 
                category="Dasturlash", 
                content="Python telegram bot library ishlatish.", 
                is_pro_only=True
            ),
            database.Lesson(
                title="Neural Networks chuqur o'rganish", 
                category="AI", 
                content="Neyron tarmoqlar va chuqur o'rganish algoritmlari.", 
                is_pro_only=True
            )
        ]
        for lesson in lessons:
            db.add(lesson)
        db.commit()