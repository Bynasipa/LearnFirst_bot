# main.py

import os
from dotenv import load_dotenv
load_dotenv()

import logging
import random
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

# Configure logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

logger = logging.getLogger(__name__)

# Load bot token from .env file
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN not found. Please add it to your .env file.")

# Content lists
jokes = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "I told my computer I needed a break, and now it won't stop sending me KitKat ads.",
    "Why did the programmer quit his job? Because he didn't get arrays."
]

motivations = [
    "Success is the sum of small efforts, repeated day in and day out.",
    "You don't have to be great to start, but you have to start to be great.",
    "Progress, not perfection."
]

productivity_tips = [
    "Use the Pomodoro Technique: 25 minutes of focused work, then a 5-minute break.",
    "Start your day by tackling your most important task first.",
    "Break large tasks into smaller, manageable steps."
]

# Reply keyboard
keyboard = [
    ["Tell me a joke", "Motivate me"],
    ["Give me a productivity tip"]
]

reply_markup = ReplyKeyboardMarkup(
    keyboard,
    resize_keyboard=True,
    one_time_keyboard=False
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a welcome message with reply buttons."""
    await update.message.reply_text(
        "Hello! I'm your friendly assistant bot.\n\n"
        "Choose an option below:",
        reply_markup=reply_markup
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle button presses and text messages."""
    user_message = update.message.text

    if user_message == "Tell me a joke":
        response = random.choice(jokes)
    elif user_message == "Motivate me":
        response = random.choice(motivations)
    elif user_message == "Give me a productivity tip":
        response = random.choice(productivity_tips)
    else:
        response = (
            "Please choose one of the options below "
            "or type /start to see the menu again."
        )

    await update.message.reply_text(response, reply_markup=reply_markup)


def main() -> None:
    """Start the bot."""
    application = ApplicationBuilder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    logger.info("Bot is starting...")
    application.run_polling()


if __name__ == "__main__":
    main()
