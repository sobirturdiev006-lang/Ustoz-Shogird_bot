from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from data.config import CHANNELS


def subscription_keyboard() -> InlineKeyboardMarkup:
    buttons = []
    for i, channel in enumerate(CHANNELS, start=1):
        buttons.append([
            InlineKeyboardButton(
                text=f"📢 {i}-kanalga obuna bo'lish",
                url=f"https://t.me/{channel.lstrip('@')}"
            )
        ])
    buttons.append([
        InlineKeyboardButton(
            text="✅ Tekshirish",
            callback_data="check_subscription"
        )
    ])
    return InlineKeyboardMarkup(inline_keyboard=buttons)