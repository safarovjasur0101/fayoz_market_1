import os
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes
load_dotenv()
async def start(update:Update, context:ContextTypes.DEFAULT_TYPE):
 await update.message.reply_text('Assalomu alaykum! FAYOZ MARKET ilovasiga xush kelibsiz.',reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton('📦 Mini App',web_app=WebAppInfo(url=os.environ['WEBAPP_URL']))]]))
app=Application.builder().token(os.environ['BOT_TOKEN']).build();app.add_handler(CommandHandler('start',start));app.run_polling()
