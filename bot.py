import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

load_dotenv()

TOKEN = os.getenv("TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

async def start(update: Update, context):
    await update.message.reply_text(
        "CONTACT ADMIN ✉️✉️\n\n"
        "Reply to this message to contact admins.\n"
        "Your message will be sent anonymously."
    )

async def forward_anon(update: Update, context):
    text = update.message.text
    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=f"🔔 New anonymous message:\n\n{text}"
    )
    await update.message.reply_text("✅ Sent to admins anonymously!")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_anon))
    print("Bot is running...")
    app.run_polling()
