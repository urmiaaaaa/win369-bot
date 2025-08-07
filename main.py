from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes
from telegram.ext import AIORateLimiter
from fastapi import FastAPI, Request
import os

# توکن و لینک لندینگ
API_TOKEN = "8389185736:AAFL5SiSlTNFUOGbirVdmzw5tZVZ6CCBY7o"
LANDING_URL = "https://landing-369win.vercel.app"
WEBHOOK_PATH = "/webhook"
WEBHOOK_URL = "https://YOUR-RENDER-URL.onrender.com/webhook"  # اینو بعد از ساخت در Render تغییر بده

# اپلیکیشن ربات
application = Application.builder() \
    .token(API_TOKEN) \
    .rate_limiter(AIORateLimiter()) \
    .build()

# دستور /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🌐 فتح الصفحة", url=LANDING_URL)]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("أهلاً بك في Win369، النسخة الخاصة بك.", reply_markup=reply_markup)

application.add_handler(CommandHandler("start", start))

# برنامه FastAPI
app = FastAPI()

@app.on_event("startup")
async def on_startup():
    await application.bot.set_webhook(url=WEBHOOK_URL)

@app.on_event("shutdown_
