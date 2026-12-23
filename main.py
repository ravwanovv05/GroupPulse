import asyncio
import logging

from aiogram import Bot, Dispatcher

from config import TOKEN, validate_config
from handlers.commands import router as commands_router
from handlers.messages import router as messages_router


async def main():
    validate_config()

    logging.basicConfig(level=logging.INFO)

    bot = Bot(token=TOKEN)
    dp = Dispatcher()

    dp.include_router(commands_router)
    dp.include_router(messages_router)

    print("GroupPulse is starting...")

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
