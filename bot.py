# bot.py
import logging
import os
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# Ambil dari env vars Railway
BOT_TOKEN = os.getenv('8457948676:AAGYFyv16B0_qDcBhFPrtc_SUvBLxXI5EiM')
SOURCE_CHAT_ID = int(os.getenv('-1001380745937'))
SOURCE_TOPIC_ID = int(os.getenv('300407'))
TARGET_CHAT_ID = os.getenv('@RekapTiketDAR_BOT')
KEYWORD = os.getenv('KEYWORD', 'INC').lower()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    if not msg or not msg.message_thread_id:
        return
    if (msg.chat_id == SOURCE_CHAT_ID and msg.message_thread_id == SOURCE_TOPIC_ID):
        text = (msg.text or msg.caption or "").lower()
        if KEYWORD in text:
            try:
                await msg.forward(chat_id=TARGET_CHAT_ID)
                logger.info(f"Forwarded: {msg.message_id}")
            except Exception as e:
                logger.error(f"Forward error: {e}")

async def post_init(app: Application):
    domain = os.getenv('RAILWAY_STATIC_URL', '')
    webhook_url = f"https://{domain}/webhook" if domain else None
    if webhook_url:
        await app.bot.set_webhook(url=webhook_url)
        logger.info(f"Webhook set: {webhook_url}")

def main():
    app = Application.builder().token(BOT_TOKEN).post_init(post_init).build()
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle_message))
    
    port = int(os.getenv('PORT', 8080))
    app.run_webhook(
        listen="0.0.0.0",
        port=port,
        url_path="/webhook",
        webhook_url=f"https://{os.getenv('RAILWAY_STATIC_URL')}/webhook"
    )

if __name__ == '__main__':
    main()
