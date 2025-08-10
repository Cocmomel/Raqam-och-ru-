import re
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

# 🔹 Loglarni yoqamiz
logging.basicConfig(level=logging.INFO)

# 🔹 Bot tokeni (ochiqcha)
BOT_TOKEN = "7515161959:AAG1dAES-uEok8T-lJMoLYWYyd2biuGUBi4"

# 🔹 Bot va dispatcher
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

# Telefon raqam formatlarini tekshiruvchi regex
phone_pattern = re.compile(r"(\+?\d{1,3}[-\s]?\(?\d+\)?[-\s]?\d+[-\s]?\d+)")

# 🔹 Guruhdagi xabarlarni tekshirish
@dp.message_handler(content_types=types.ContentType.TEXT)
async def check_for_phone_number(message: types.Message):
    if phone_pattern.search(message.text):
        try:
            await message.delete()  # Xabarni o‘chiradi
            await message.answer(
                f"🚫 @{message.from_user.username or message.from_user.full_name}, guruhda raqam yozish taqiqlangan!"
            )
        except:
            pass

# 🔹 /start buyrug‘i
@dp.message_handler(commands=['start'])
async def start_command(message: types.Message):
    await message.reply("✅ Bot ishga tushdi. Guruhda telefon raqam yozish taqiqlangan.")

# 🔹 Botni ishga tushirish
if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
