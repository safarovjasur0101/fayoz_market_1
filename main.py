import asyncio
import os
import logging
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart, Command, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import WebAppInfo, MenuButtonWebApp, ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton
from app import db, is_admin, ADMIN, TOKEN, OWNERS, make_login_code

WEBAPP_URL = (os.getenv('WEBAPP_URL') or os.getenv('RENDER_EXTERNAL_URL') or '').rstrip('/')
ADMIN_PHONE = os.getenv('ADMIN_PHONE', '+998 91-474-44-89')
logging.basicConfig(level=logging.INFO)
dp = Dispatcher()
dp.message.filter(F.chat.type == "private")

class AdminState(StatesGroup):
    add = State()
    remove = State()

def menu(uid):
    rows = [[KeyboardButton(text='📱 Marketga kirish')], [KeyboardButton(text='📞 Aloqa')]]
    if uid in OWNERS:
        rows += [[KeyboardButton(text='➕ Admin qo‘shish'), KeyboardButton(text='➖ Admin o‘chirish')], [KeyboardButton(text='👥 Adminlar')]]
    return ReplyKeyboardMarkup(keyboard=rows, resize_keyboard=True)

@dp.message(CommandStart())
async def start(message: types.Message, state: FSMContext, bot: Bot):
    if message.chat.type != 'private': return
    await state.clear()
    await bot.set_chat_menu_button(chat_id=message.chat.id, menu_button=MenuButtonWebApp(text='Marketga kirish', web_app=WebAppInfo(url=WEBAPP_URL)))
    await message.answer(f'Assalomu alaykum, {message.from_user.first_name}!\nFAYOZ MARKET botiga xush kelibsiz.', reply_markup=menu(message.from_user.id))
    await open_market(message)

@dp.message(F.text == '📱 Marketga kirish')
async def open_market(message: types.Message):
    await message.answer('Marketni quyidagi tugma orqali oching:', reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text='🛍 Marketni ochish', web_app=WebAppInfo(url=WEBAPP_URL))]]))

@dp.message(Command('login'))
async def login_code(message: types.Message):
    code=make_login_code(message.from_user.id)
    await message.answer('Bir martalik kirish kodi (5 daqiqa). Hech kimga bermang. Mini App ichidagi kod maydoniga kiriting:\n'+code)

@dp.message(Command('cancel'))
async def cancel(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer('Bekor qilindi.', reply_markup=menu(message.from_user.id))

@dp.message(StateFilter(None), F.text == '📞 Aloqa')
async def contact(message: types.Message):
    await message.answer(f'FAYOZ MARKET — Aloqa\nTelefon: {ADMIN_PHONE}\nBot: @Fayoz_ustaxona_bot')

@dp.message(Command('addadmin'))
@dp.message(F.text == '➕ Admin qo‘shish')
async def add(message: types.Message, state: FSMContext):
    if message.from_user.id not in OWNERS or message.chat.type != 'private': return
    await state.set_state(AdminState.add)
    await message.answer('Yangi admin Telegram ID raqamini yuboring. /cancel — bekor qilish.')

@dp.message(Command('removeadmin'))
@dp.message(F.text == '➖ Admin o‘chirish')
async def remove(message: types.Message, state: FSMContext):
    if message.from_user.id not in OWNERS or message.chat.type != 'private': return
    await state.set_state(AdminState.remove)
    await message.answer('O‘chiriladigan admin ID raqamini yuboring.')

@dp.message(Command('admins'))
@dp.message(F.text == '👥 Adminlar')
async def admins(message: types.Message):
    if message.from_user.id not in OWNERS or message.chat.type != 'private': return
    with db() as c: ids = [str(r[0]) for r in c.execute('SELECT uid FROM admins ORDER BY uid')]
    await message.answer(f'Asosiy adminlar: {", ".join(map(str, sorted(OWNERS)))}\nQo‘shimcha adminlar: '+(', '.join(ids) or 'Yo‘q'))

@dp.message(AdminState.add)
@dp.message(AdminState.remove)
async def finish(message: types.Message, state: FSMContext):
    if message.from_user.id not in OWNERS or message.chat.type != 'private':
        await state.clear(); return
    try:
        uid = int(message.text or '')
        if not 0 < uid < 2**53 or uid in OWNERS: raise ValueError
    except ValueError:
        await message.answer('To‘g‘ri Telegram ID kiriting (asosiy admin ID emas).'); return
    adding = await state.get_state() == AdminState.add.state
    with db() as c:
        c.execute('INSERT OR IGNORE INTO admins(uid) VALUES(?)' if adding else 'DELETE FROM admins WHERE uid=?', (uid,))
    await state.clear()
    await message.answer(f'Admin {uid}: '+('qo‘shildi' if adding else 'o‘chirildi'), reply_markup=menu(message.from_user.id))

async def main():
    if not TOKEN or not WEBAPP_URL.startswith('https://') or 'github.io' in WEBAPP_URL or 'YOUR-DOMAIN' in WEBAPP_URL:
        raise SystemExit('.env faylida BOT_TOKEN va Python hosting HTTPS WEBAPP_URL sozlang (GitHub Pages emas).')
    async with Bot(token=TOKEN) as bot:
        await bot.delete_webhook(drop_pending_updates=False)
        await dp.start_polling(bot, handle_signals=False)

if __name__ == '__main__': asyncio.run(main())
