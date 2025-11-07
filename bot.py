import os
import secrets
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "🎮 Welcome to Random Games Bot 🎲\n"
        "Play:\n"
        "• /dice\n"
        "• /coin\n"
        "• /colour"
    )

async def dice(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await context.bot.send_dice(chat_id=update.effective_chat.id)

async def coin(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    outcomes = ["HEADS", "TAILS", "TIE"]
    result = secrets.choice(outcomes)
    await update.message.reply_text(result)

async def colour(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    outcomes = ["🔴 RED", "🔵 BLUE", "🟢 GREEN"]
    result = secrets.choice(outcomes)
    await update.message.reply_text(result)

def main() -> None:
    application = Application.builder().token(os.getenv("TOKEN")).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("dice", dice))
    application.add_handler(CommandHandler("coin", coin))
    application.add_handler(CommandHandler("colour", colour))

    application.run_polling()

if __name__ == "__main__":
    main()
