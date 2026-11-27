import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher

from config import settings
from handlers.routes import router

bot = Bot(token=settings.BOT_TOKEN.get_secret_value())
dp = Dispatcher()
dp.include_router(router=router)

async def main():
    
    await dp.start_polling(bot)
    await bot.delete_webhook(drop_pending_updates=True)

if __name__ == "__main__":
    print("On")
    logging.basicConfig(
        level=logging.INFO,
        stream=sys.stdout,
        format="%(asctime)s - [%(levelname)s] - %(name)s - %(message)s",
    )
    asyncio.run(main())