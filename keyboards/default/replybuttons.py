from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

start_button = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton("Sherik kerak"),
            KeyboardButton("Ish joyi kerak")
        ],
        [
            KeyboardButton("Xodim kerak"),
            KeyboardButton("Ustoz kerak")
        ],
        [
            KeyboardButton("Shogird kerak")
        ]
    ],
    resize_keyboard=True
)
