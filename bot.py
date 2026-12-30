import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🎬 Мәтіннен видео", callback_data="text")],
        [InlineKeyboardButton("🖼️ Суреттен видео", callback_data="image")],
        [InlineKeyboardButton("🎙️ Дауыс жасау", callback_data="voice")]
    ]

    await update.message.reply_text(
        "🌟 NUR AI-ға қош келдіңіз!\n\n"
        "Мен сізге видео жасауға көмектесемін!",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("NUR AI іске қосылды!")
app.run_polling()
