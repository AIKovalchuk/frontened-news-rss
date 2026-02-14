import asyncio
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from app.bot import bot
from app.feeds import FEEDS
from app.publisher import NewsPublisher
from app.config import CHECK_INTERVAL_MINUTES

    
async def main():
    publisher = NewsPublisher(bot)

    scheduler = AsyncIOScheduler()
    scheduler.add_job(
        publisher.check_and_publish,
        "interval",
        minutes=CHECK_INTERVAL_MINUTES,
        args=[FEEDS]
    )
    scheduler.start()

    print("Frontend News Bot started...")
    await asyncio.Event().wait()


# if __name__ == "__main__":
#     asyncio.run(main())

# Узнать чат айди и тред айди
# import asyncio
# from aiogram import Dispatcher, types
# from app.bot import bot

# dp = Dispatcher()

# @dp.message()
# async def debug(message: types.Message):
#     print("CHAT ID:", message.chat.id)
#     print("THREAD ID:", message.message_thread_id)

# async def main():
#     print("Bot started...")
#     await dp.start_polling(bot)

# if __name__ == "__main__":
#     asyncio.run(main())