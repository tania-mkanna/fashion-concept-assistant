from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

user_state = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_state[update.effective_chat.id] = {"step": 1}
    await update.message.reply_text(
        "👋 Welcome to Fashion Concept Assistant\n"
        "Inspired by The F* Word platform.\n\n"
        "What is your brand name?"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    state = user_state.get(chat_id)

    if not state:
        await update.message.reply_text("Type /start to begin.")
        return

    step = state["step"]
    text = update.message.text

    if step == 1:
        state["brand"] = text
        state["step"] = 2
        await update.message.reply_text(
            "Great! What garment do you want to create?\n"
            "(e.g. dress, jacket, hoodie)"
        )

    elif step == 2:
        state["garment"] = text
        state["step"] = 3
        await update.message.reply_text(
            "What style direction?\n"
            "minimal / streetwear / luxury"
        )

    elif step == 3:
        style = text.lower()
        brand = state["brand"]
        garment = state["garment"]

        concept = generate_concept(brand, garment, style)

        await update.message.reply_text(concept)
        user_state.pop(chat_id)

def generate_concept(brand, garment, style):
    return (
        "✨ AI Concept Generated ✨\n\n"
        f"Brand: {brand}\n"
        f"Garment: {garment}\n"
        f"Style: {style.capitalize()}\n\n"
        "Concept:\n"
        f"{style.capitalize()} {garment} designed for fast iteration, "
        "optimized construction, and reduced production waste.\n\n"
        "Thanks for testing!"
    )

def main():
    app = ApplicationBuilder().token("token").build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
