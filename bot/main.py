import asyncio
import logging
import os
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import requests
from dotenv import load_dotenv

load_dotenv()

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO
)
logger = logging.getLogger(__name__)

TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN', 'your_telegram_token_here')
API_BASE_URL = os.getenv('API_BASE_URL', 'http://localhost:8000')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    telegram_id = str(user.id)
    username = user.username or user.first_name
    
    # Register user with API
    try:
        response = requests.post(f"{API_BASE_URL}/api/auth/register", json={
            "telegram_id": telegram_id,
            "username": username
        })
        user_data = response.json()
        
        keyboard = [
            [
                InlineKeyboardButton("🆓 Bepul versiya", callback_data="free_trial"),
                InlineKeyboardButton("⭐ PRO obuna", callback_data="upgrade_pro"),
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(
            f"Assalomu alaykum {username}! 👋\n\n"
            f"Men Uzbek AI Guide botiman! Sizga dasturlash va AI o'rganishda yordam beraman.\n\n"
            f"Siz bepul versiyani sinab ko'rmoqchimisiz? Yoki PRO versiyaga o'ting?\n\n"
            f"🆓 Bepul: 3 AI so'rov/kun, 5 dars, 1 test/kun\n"
            f"⭐ PRO: Cheksiz AI so'rov, barcha darslar, cheksiz testlar",
            reply_markup=reply_markup
        )
    except Exception as e:
        logger.error(f"Error registering user: {e}")
        await update.message.reply_text("Xatolik yuz berdi. Iltimos qayta urinib ko'ring.")

async def my_plan(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Show current user plan."""
    user = update.effective_user
    telegram_id = str(user.id)
    
    try:
        response = requests.get(f"{API_BASE_URL}/api/user/{telegram_id}")
        if response.status_code == 200:
            user_data = response.json()
            plan_type = user_data['plan_type']
            daily_queries = user_data['daily_ai_queries']
            
            if plan_type == "free":
                plan_text = f"🆓 Bepul ({daily_queries}/3 AI so'rov)"
                remaining = 3 - daily_queries
                await update.message.reply_text(
                    f"Sizning rejangiz: {plan_text}\n"
                    f"Qolgan so'rovlar: {remaining}\n\n"
                    f"PRO obunaga o'tish uchun /upgrade buyrug'ini bosing!"
                )
            else:
                await update.message.reply_text(
                    f"⭐ PRO foydalanuvchi (Cheksiz)\n"
                    f"Bugungi so'rovlar: {daily_queries}\n\n"
                    f"Barcha imkoniyatlardan foydalaning! 🚀"
                )
        else:
            await update.message.reply_text("Foydalanuvchi topilmadi. /start buyrug'ini bosing.")
    except Exception as e:
        logger.error(f"Error getting user plan: {e}")
        await update.message.reply_text("Xatolik yuz berdi. Iltimos qayta urinib ko'ring.")

async def upgrade(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send upgrade link."""
    keyboard = [
        [InlineKeyboardButton("💳 PRO obuna", url="https://uzbek-aiguide.onrender.com/upgrade")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "⭐ PRO obunaga o'ting va barcha imkoniyatlardan foydalaning!\n\n"
        "🔥 PRO obuna afzalliklari:\n"
        "• Cheksiz AI so'rovlar\n"
        "• Barcha darslar (50+)\n"
        "• Cheksiz testlar\n"
        "• Rasmiy sertifikatlar\n"
        "• Premium qo'llab-quvvatlash\n\n"
        "💰 Narxi: atiga 5,000 so'm/oy",
        reply_markup=reply_markup
    )

async def ai_query(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle AI queries."""
    user = update.effective_user
    telegram_id = str(user.id)
    query = ' '.join(context.args) if context.args else "AI haqida ma'lumot bering"
    
    try:
        response = requests.post(f"{API_BASE_URL}/api/ai-query", params={
            "telegram_id": telegram_id,
            "query": query
        })
        
        if response.status_code == 200:
            data = response.json()
            await update.message.reply_text(
                f"🤖 AI Javob:\n{data['response']}\n\n"
                f"Qolgan so'rovlar: {data['remaining_queries']}"
            )
        elif response.status_code == 429:
            keyboard = [
                [InlineKeyboardButton("⭐ PRO obuna", callback_data="upgrade_pro")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await update.message.reply_text(
                "❌ Siz chegarangizni o'tib ketdingiz. PRO obunaga o'ting!\n\n"
                "PRO obuna bilan cheksiz AI so'rovlar!",
                reply_markup=reply_markup
            )
        else:
            await update.message.reply_text("Xatolik yuz berdi. Qayta urinib ko'ring.")
    except Exception as e:
        logger.error(f"Error making AI query: {e}")
        await update.message.reply_text("Xatolik yuz berdi. Iltimos qayta urinib ko'ring.")

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle button callbacks."""
    query = update.callback_query
    await query.answer()
    
    if query.data == "free_trial":
        await query.edit_message_text(
            "🆓 Bepul versiyaga xush kelibsiz!\n\n"
            "Sizning imkoniyatlaringiz:\n"
            "• 3 AI so'rov/kun\n"
            "• 5 ta bepul dars\n"
            "• 1 test/kun\n\n"
            "Buyruqlar:\n"
            "/ai [so'rovingiz] - AI bilan suhbatlashing\n"
            "/my_plan - rejangizni ko'ring\n"
            "/upgrade - PRO obunaga o'ting"
        )
    elif query.data == "upgrade_pro":
        keyboard = [
            [InlineKeyboardButton("💳 PRO obuna", url="https://uzbek-aiguide.onrender.com/upgrade")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await query.edit_message_text(
            "⭐ PRO obunaga o'ting!\n\n"
            "🔥 PRO obuna afzalliklari:\n"
            "• Cheksiz AI so'rovlar\n"
            "• Barcha darslar (50+)\n"
            "• Cheksiz testlar\n"
            "• Rasmiy sertifikatlar\n\n"
            "💰 Narxi: 5,000 so'm/oy",
            reply_markup=reply_markup
        )

async def lessons(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Show available lessons."""
    user = update.effective_user
    telegram_id = str(user.id)
    
    try:
        response = requests.get(f"{API_BASE_URL}/api/lessons", params={"telegram_id": telegram_id})
        if response.status_code == 200:
            data = response.json()
            lessons_list = data['lessons']
            user_plan = data['user_plan']
            
            message = f"📚 Mavjud darslar ({user_plan}):\n\n"
            for i, lesson in enumerate(lessons_list[:5], 1):
                pro_badge = " 🔒" if lesson['is_pro_only'] else ""
                message += f"{i}. {lesson['title']}{pro_badge}\n"
            
            if user_plan == "free":
                message += "\n🔒 = PRO obuna kerak\n/upgrade - PRO obunaga o'ting"
                
            await update.message.reply_text(message)
        else:
            await update.message.reply_text("Darslar yuklanmadi. Qayta urinib ko'ring.")
    except Exception as e:
        logger.error(f"Error getting lessons: {e}")
        await update.message.reply_text("Xatolik yuz berdi.")

def main() -> None:
    """Start the bot."""
    if TELEGRAM_TOKEN == 'your_telegram_token_here':
        print("❌ TELEGRAM_TOKEN o'rnatilmagan!")
        print("Iltimos .env faylida TELEGRAM_TOKEN ni o'rnating")
        return
    
    # Create the Application
    application = Application.builder().token(TELEGRAM_TOKEN).build()
    
    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("my_plan", my_plan))
    application.add_handler(CommandHandler("upgrade", upgrade))
    application.add_handler(CommandHandler("ai", ai_query))
    application.add_handler(CommandHandler("lessons", lessons))
    application.add_handler(CallbackQueryHandler(button_callback))
    
    # Run the bot
    print("🤖 Uzbek AI Guide bot ishga tushdi!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()