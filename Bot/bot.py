import logging
from aiogram import Bot, Dispatcher, executor, types
from datetime import datetime, timedelta
import asyncio
import os

API_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_LINK = os.getenv("CHANNEL_LINK")
CARD_INFO = os.getenv("CARD_INFO")

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)
user_db = {}

@dp.message_handler(commands=["start"])
async def send_welcome(message: types.Message):
    user_id = message.from_user.id
    user_db[user_id] = {"expires": None}
    await message.answer(f"Привет! Подписка стоит 350₽ на 30 дней.
"
                         f"Переведи на карту: {CARD_INFO}
"
                         f"После оплаты нажми /paid")

@dp.message_handler(commands=["paid"])
async def confirm_payment(message: types.Message):
    user_id = message.from_user.id
    # Здесь ручная проверка
    await message.answer("Спасибо! Мы проверим оплату и дадим доступ.")

@dp.message_handler(commands=["extend"])
async def extend_info(message: types.Message):
    await message.answer("Хочешь продлить? Переведи 350₽ и нажми /paid.")

async def notify_expiring():
    while True:
        for user_id, data in user_db.items():
            exp = data.get("expires")
            if exp and datetime.now() + timedelta(days=3) >= exp:
                try:
                    await bot.send_message(user_id, "⏳ Через 3 дня закончится подписка. Продли, чтобы не потерять доступ!")
                except:
                    pass
        await asyncio.sleep(86400)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    loop = asyncio.get_event_loop()
    loop.create_task(notify_expiring())
    from aiogram import executor
    executor.start_polling(dp, skip_updates=True)
