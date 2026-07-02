from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandHelp

from filters.private_filter import IsPrivate
from keyboards.default.replybuttons import start_button
from loader import dp


@dp.message_handler(CommandHelp(), IsPrivate())
async def bot_help(message: types.Message):
    await message.answer("""
    Tramplin faollari tomonidan tuzilgan Ustoz-Shogird boti. 

Bu yerda Programmalash bo`yicha
  #Ustoz,  
  #Shogird,
  #oquvKursi,
  #Sherik,  
  #Xodim va 
  #IshJoyi 
 topishingiz mumkin. 

E'lon berish: @UstozShogirdBot

Admin @Dev_Sobir""", reply_markup=start_button)
