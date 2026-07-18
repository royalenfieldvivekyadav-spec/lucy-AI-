from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters
from gtts import gTTS
import os

BOT_TOKEN = '8910525696:AAGEgiGW41r8N0Yq-JKm_OwHSSaHe5kKzVg'

async def text_to_audio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    tts = gTTS(text=text, lang="hi")
    filename = "voice.mp3"
    tts.save(filename)

    await update.message.reply_voice(voice=open(filename, "rb"))

    os.remove(filename)

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_to_audio))

print("Bot is Running...")

app.run_polling()