from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart
from aiogram.types import CallbackQuery

from loader import dp
from keyboards.default.replybuttons import start_button
from filters.private_filter import IsPrivate
from filters.group_filter import IsGroup
from filters.admin_filter import AdminFilter


@dp.message_handler(CommandStart(), IsPrivate())
async def bot_start(message: types.Message):
    await message.answer(
        f"""Assalom alaykum, {message.from_user.full_name}!\nUstozShogird kanalining rasmiy botiga xush kelibsiz!\n\n/help yordam buyrugi orqali nimalarga qodir ekanligimni bilib oling!""",
        reply_markup=start_button)


@dp.message_handler(text="help")
async def help(message: types.Message):
    await message.answer("""
    UzGeeks faollari tomonidan tuzilgan Ustoz-Shogird kanali. 

Bu yerda Programmalash bo`yicha
  #Ustoz,  
  #Shogird,
  #oquvKursi,
  #Sherik,  
  #Xodim va 
  #IshJoyi 
 topishingiz mumkin. 

E'lon berish: @UstozShogirdBot

Admin @UstozShogirdAdminBot""", reply_markup=start_button)


@dp.callback_query_handler(text="ha")
async def ha(callback: CallbackQuery):
    await callback.answer()
    await callback.message.delete()
    await callback.message.answer(text="Asosiy menu", reply_markup=start_button)


@dp.callback_query_handler(text="yoq")
async def yoq(callback: CallbackQuery):
    await callback.answer()
    await callback.message.delete()
    await callback.message.answer(text="Asosiy menu", reply_markup=start_button)
