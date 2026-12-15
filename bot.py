import asyncio
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
import yt_dlp

TOKEN = os.environ.get("BOT_TOKEN", "").strip()

def get_info(url: str):
    ydl_opts = {"quiet": True, "noplaylist": True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        title = info.get("title", "Video")
        height = info.get("height") or "Unknown"
        return title, height

async def handle_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = (update.message.text or "").strip()
    if not url.startswith(("http://", "https://")):
        await update.message.reply_text("Bhai koi sahi video link bhej.")
        return

    wait_msg = await update.message.reply_text("Link check kar raha hoon...")
    try:
        title, height = get_info(url)
        await wait_msg.edit_text(f"Mil gaya!\nTitle: {title}\nMax Quality: {height}p")
    except Exception as e:
        await wait_msg.edit_text(f"Error aaya: {e}")

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN environment variable set nahi hai!")
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_msg))
    print("Bot start ho gaya...")
    app.run_polling()

if __name__ == "__main__":
    main()
    
