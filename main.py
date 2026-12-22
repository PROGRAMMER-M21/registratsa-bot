from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
    ConversationHandler,
)
import db

TOKEN = "9290813148:AAEO-Qqg-IQhKMaM5Z47w7CPTsLLIUOudcA"

NAME, PHONE, LOCATION = range(3)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = db.get_user(update.effective_user.id)
    if user:
        return await edit_menu(update, context)

    await update.message.reply_text(
        "Assalomu alaykum\n\nIsm va familiya kiriting:"
    )
    return NAME


async def get_name(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["name"] = update.message.text
    await update.message.reply_text(
        "Telefon raqam yuboring:",
        reply_markup=ReplyKeyboardMarkup(
            [[KeyboardButton("Yuborish", request_contact=True)]],
            resize_keyboard=True,
        ),
    )
    return PHONE


async def get_phone(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["phone"] = update.message.contact.phone_number
    await update.message.reply_text(
        "Location yuboring:",
        reply_markup=ReplyKeyboardMarkup(
            [[KeyboardButton("Yuborish", request_location=True)]],
            resize_keyboard=True,
        ),
    )
    return LOCATION


async def get_location(update: Update, context: ContextTypes.DEFAULT_TYPE):
    loc = update.message.location

    db.add_users(
        update.effective_user.id,
        context.user_data["name"],
        context.user_data["phone"],
        loc.latitude,
        loc.longitude,
    )

    await update.message.reply_text("Muvaffaqiyatli yakunlandi!")
    return await edit_menu(update, context)


async def edit_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Ma'lumotlarni tahrirlash:",
        reply_markup=ReplyKeyboardMarkup(
            [
                ["Ism familiya"],
                ["Telefon raqam"],
            ],
            resize_keyboard=True,
        ),
    )
    return ConversationHandler.END


def main():
    db.create_table()

    app = Application.builder().token(TOKEN).build()

    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_name)],
            PHONE: [MessageHandler(filters.CONTACT, get_phone)],
            LOCATION: [MessageHandler(filters.LOCATION, get_location)],
        },
        fallbacks=[],
    )

    app.add_handler(conv)
    app.run_polling()


if __name__ == "__main__":
    main()
