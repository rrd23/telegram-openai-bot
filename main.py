import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart

from config import TELEGRAM_TOKEN
from handlers import start, handle_message

async def main():
    bot = Bot(token=TELEGRAM_TOKEN)
    dp = Dispatcher()
    dp.message.register(start, CommandStart())
    dp.message.register(handle_message, F.text & ~F.text.startswith('/'))
    print("🤖 Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
