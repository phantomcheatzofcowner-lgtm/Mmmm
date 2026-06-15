from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters, ConversationHandler

# Aapka Bot Token - Screenshot_2026-06-15-17-48-27-870_org.telegram.messenger.jpg se liya gaya
BOT_TOKEN = "8575881549:AAGEv-bn7a85PJFUM2iqREddXewCDV1gWM"

# Aapka Username ID
MY_ID = "@CHEATS_RUN" 

# States
GET_DETAILS, GET_ISSUE, GET_EMAIL = range(3)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "PLEASE ENTER THE FOLLOWING THINGS-\n\n"
        "NAME-\n"
        "USERNAME-\n"
        "PASSWORD-\n"
        "DEVICE-\n"
        "DATE-"
    )
    return GET_DETAILS

async def get_details(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['details'] = update.message.text
    await update.message.reply_text("Pls describe your log about the issue/issues you are facing")
    return GET_ISSUE

async def get_issue(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['issue'] = update.message.text
    await update.message.reply_text("plz give us your email-id")
    return GET_EMAIL

async def get_email(update: Update, context: ContextTypes.DEFAULT_TYPE):
    email = update.message.text
    details = context.user_data['details']
    issue = context.user_data['issue']
    
    final_report = (
        f"🚨 NEW LOG REPORT RECEIVED 🚨\n\n"
        f"{details}\n\n"
        f"ISSUE: {issue}\n\n"
        f"EMAIL: {email}"
    )
    
    # Report @CHEATS_RUN par bhej di jayegi
    await context.bot.send_message(chat_id=MY_ID, text=final_report)
    
    keyboard = [[InlineKeyboardButton("JOIN UPDATE CHANNEL", url="https://t.me/+XKTSMvG7x8dhMDE1")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "YOUR LOG HAS BEEN REPORTED TO OUR OFFICIAL LOG SUPPORT SERVER.",
        reply_markup=reply_markup
    )
    return ConversationHandler.END

if __name__ == '__main__':
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            GET_DETAILS: [MessageHandler(filters.TEXT & (~filters.COMMAND), get_details)],
            GET_ISSUE: [MessageHandler(filters.TEXT & (~filters.COMMAND), get_issue)],
            GET_EMAIL: [MessageHandler(filters.TEXT & (~filters.COMMAND), get_email)],
        },
        fallbacks=[]
    )
    
    app.add_handler(conv_handler)
    app.run_polling()
    