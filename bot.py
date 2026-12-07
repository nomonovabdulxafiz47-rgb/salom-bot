import asyncio
import logging
import os
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart

# Bot tokenini shu yerga yozing yoki muhit o'zgaruvchisidan (env) oling
BOT_TOKEN = os.getenv("BOT_TOKEN", "SIZNING_BOT_TOKENINGIZ")

# Loglarni yoqish (xatoliklarni ko'rib turish uchun)
logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# /start buyrug'iga javob
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer("Assalomu alaykum! Menga 'salom' deb yozing.")

# "salom" so'ziga "alik" deb javob qaytarish
@dp.message(F.text.lower() == "salom")
async def reply_salom(message: types.Message):
    await message.answer("Alik!")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
