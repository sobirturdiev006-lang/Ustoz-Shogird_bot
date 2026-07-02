from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

verify_button = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton("✅ Ha", callback_data="ha"),
            InlineKeyboardButton("❌ Yo'q", callback_data="yoq"),
        ]
    ]
)