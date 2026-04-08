from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "8707181233:AAF2wA4OisAXYQNxzatPNPJb8wtC_am2z6E"

async def get_file_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message

    # 🎥 Video
    if msg.video:
        await msg.reply_text(f"VIDEO_ID:\n{msg.video.file_id}")
        return

    # 🎧 Audio
    if msg.audio:
        await msg.reply_text(f"AUDIO_ID:\n{msg.audio.file_id}")
        return

    # 📦 Document (APK)
    if msg.document:
        await msg.reply_text(f"DOCUMENT_ID:\n{msg.document.file_id}")
        return

    # 🖼️ Photo (optional)
    if msg.photo:
        await msg.reply_text(f"PHOTO_ID:\n{msg.photo[-1].file_id}")
        return

    await msg.reply_text("❌ Send video, audio, or APK file")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(MessageHandler(filters.ALL, get_file_id))

app.run_polling()
