from aiogram.types import *

def get_main_kb():
    buttons = [
        [KeyboardButton(text="🔍 Мой IP и MAC")],
        [KeyboardButton(text="📊 История запросов")]
    ]

    keyboard = ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard= True,
        input_field_placeholder= "Выберите действие в меню"
    )

    return keyboard