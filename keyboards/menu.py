from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="мой профиль", callback_data="menu:profile"),
                InlineKeyboardButton(text="оставить заявку", callback_data="menu:request")
            ]
        ]
    )
        