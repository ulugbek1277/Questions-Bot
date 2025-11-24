import asyncio
from aiogram import Dispatcher, Bot
from aiogram.fsm.storage.memory import MemoryStorage
from config import BOT_TOKEN
from handlers import start, game, leaderboard, daily
from utils.db import init_db

# Bot va Dispatcher yaratish
bot = Bot(token=BOT_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

# Handlerlarni ro'yxatga olish
dp.include_router(start.router)
dp.include_router(game.router)
dp.include_router(leaderboard.router)
dp.include_router(daily.router)

async def main():
    """Asosiy ishga tushirish funksiyasi"""
    print("🤖 Bot ishga tushmoqda...")
    
    # Database'ni initsial qilish
    await init_db()
    print("✅ Database ishga tushdi")
    
    # Polling boshlash
    try:
        print("✅ Bot polling rejimda ishga tusha boshladi")
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())