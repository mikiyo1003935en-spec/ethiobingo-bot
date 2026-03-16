from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8551480846:AAFMWCSfF5xx1psTK1a5OVyfzIWjkSjNOH8"

players = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome to Ethiopian Bingo Bot!")

async def join(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user.username

    if user not in players:
        players.append(user)
        await update.message.reply_text("You joined the game!")
    else:
        await update.message.reply_text("You are already in the game.")

async def players_list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Total players: {len(players)}")

print("Bot is starting...")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("join", join))
app.add_handler(CommandHandler("players", players_list))

app.run_polling()