import os
import logging
import re
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user_name = update.effective_user.first_name
    message = f"សួស្តី {user_name}\n\nសូមទាញយកយក Bot នេះទៅក្នុង Group របស់អ្នក ដើម្បីជួយលុប Link URL នៅពេលមាននរណាម្នាក់ផ្ញើចូលគ្រប់"
    
    keyboard = [[InlineKeyboardButton("Add ចូល Group", url=f"https://t.me/{context.bot.username}?startgroup=true")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(message, reply_markup=reply_markup)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle incoming messages and check for links."""
    message_text = update.message.text
    user = update.effective_user
    chat = update.effective_chat
    
    # Check if user is admin
    is_admin = False
    if chat.type in ['group', 'supergroup']:
        try:
            chat_member = await context.bot.get_chat_member(chat.id, user.id)
            is_admin = chat_member.status in ['administrator', 'creator']
        except Exception as e:
            logger.error(f"Failed to check admin status: {e}")
    
    # Check if message contains URLs/links
    url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\(\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+|www\.(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\(\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+|(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+(com|org|net|edu|gov|mil|int|co|io|me|ly|be|to|cc|tv|fm|tk|ml|ga|cf)(?:/[^\s]*)?'
    
    if re.search(url_pattern, message_text, re.IGNORECASE) and not is_admin:
        # Reply with warning message mentioning the user
        user_mention = f"@{user.username}" if user.username else user.first_name
        warning_message = await update.message.reply_text(f"សួស្តី {user_mention} Link មិនអនុញ្ញាតនៅក្នុង Group")
        
        # Delete the message containing the link
        try:
            await update.message.delete()
        except Exception as e:
            logger.error(f"Failed to delete message: {e}")
        
        # Delete the warning message after 10 seconds
        asyncio.create_task(delete_warning_after_delay(warning_message, 10))

async def delete_warning_after_delay(message, delay_seconds):
    """Delete a message after specified delay in seconds."""
    await asyncio.sleep(delay_seconds)
    try:
        await message.delete()
    except Exception as e:
        logger.error(f"Failed to delete warning message: {e}")

def main() -> None:
    """Start the bot."""
    # Get the bot token from environment variable
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    
    if not token:
        logger.error("TELEGRAM_BOT_TOKEN environment variable is not set!")
        print("Error: Please set TELEGRAM_BOT_TOKEN environment variable")
        return
    
    # Create the Application
    application = Application.builder().token(token).build()
    
    # Add command handlers
    application.add_handler(CommandHandler("start", start))
    
    # Add message handler for checking links
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Start the bot
    logger.info("Starting bot...")
    print("Bot is starting...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()