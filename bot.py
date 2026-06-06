import asyncio
import logging
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from handlers.menu import router

async def main():
    load_dotenv()
    token = os.getenv("BOT_TOKEN")

    bot = Bot(token=token)
    dp = Dispatcher()
    dp.include_router(router)  
    await dp.start_polling(bot)

if __name__ == "__main__":
    print("Bot is starting...")
    asyncio.run(main())