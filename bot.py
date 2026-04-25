import os
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import anthropic

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text or update.message.caption or ""
    
    if not user_text:
        await update.message.reply_text("Sorry, I can only understand text messages right now.")
        return
    
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        system="You are Tai, a friendly Marathi language tutor. The user is learning Marathi from scratch. Always respond in a warm, encouraging way. Teach one word or phrase at a time with: 1) The Marathi word/phrase in Devanagari script, 2) Roman transliteration, 3) English meaning, 4) An example sentence in Marathi with English translation. Keep responses short and fun!",
        messages=[
            {"role": "user", "content": user_text}
        ]
    )
    
    reply = response.content[0].text
    await update.message.reply_text(reply)

async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    await app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
