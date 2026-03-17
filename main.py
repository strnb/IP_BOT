import asyncio
import os
from http.client import responses
from dotenv import load_dotenv
from aiogram import  F, Dispatcher, Bot, types
from aiogram.filters import Command
from utils.network_tools import get_network_info
from database.db_main import save_log_to_db
from database.db_main import check_db_connection
from keyboards import get_main_kb
from database.db_main import get_user_history

load_dotenv()
bot = Bot(token= os.getenv("BOT_TOKEN"))
dp = Dispatcher()

@dp.message(F.text == "📊 История запросов")
async def show_history(message: types.Message):
    history = get_user_history(message.from_user.id)

    if not history:
        await message.answer("Ваша история пока пуста.")
        return

    response = "📜 **Последние 5 запросов:**\n\n"
    for i, row in enumerate(history, 1):
        date_str = row[0].strftime("%d.%m %H:%M")
        response += f"{i}.  {date_str} | 🏠 `{row[1]}` | 🌐 `{row[2]}`\n"

    await message.answer(response, parse_mode="Markdown")

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! Нажми на кнопку ниже, чтобы получить данные.",
        reply_markup=get_main_kb()
    )

@dp.message(F.text == "🔍 Мой IP и MAC")
async def handle_ip_request(message: types.Message):
    status_msg = await message.answer("⏳ Собираю данные, подождите...")

    local_ip, external_ip, mac = get_network_info()
    save_log_to_db(
        user_id=message.from_user.id,
        username=message.from_user.username,
        local_ip=local_ip,
        external_ip=external_ip,
        mac=mac
    )

    response_text= (
        f"🖥 **Ваши сетевые данные сервера:**\n\n"
        f"🏠 Локальный IP: `{local_ip}`\n"
        f"🌐 Внешний IP: `{external_ip}`\n"
        f"🆔 MAC-адрес: `{mac}`\n\n"
        f"✅ Данные успешно сохранены в лог базы данных."
    )
    await status_msg.edit_text(response_text, parse_mode= "Markdown")

async def main():
    if not check_db_connection():
        print("Ошибка: База данных недоступна")
        return
    else:
        print("Бот работает")
        await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен пользователем")

