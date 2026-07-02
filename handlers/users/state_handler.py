from aiogram.types import Message
from loader import dp, bot


@dp.message_handler(text="Reklama")
async def reklama(message: Message):
    users = [
        5530674881
    ]

    text = "Kutib oling - REKLAMA!"
    # video = "BAACAgIAAxkBAAMwaYIDg4NAc18b67-qB58vqp4dY64AAnpTAAKcQYhIU3X64uwVE1s4BA"
    for user in users:
        await bot.send_message(user, text=text)
        # await bot.send_video(user, video=video)
    await bot.send_message(message.from_user.id, text=text)