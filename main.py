import logging

from aiogram import Bot, Dispatcher

import environs
from config.loader import settings
from handlers.user.text import router as user_router
from handlers.admin.text import router as admin_router



env = environs.Env()
env.read_env('.env')


async def main():
    logging.basicConfig(level=logging.INFO)

    bot = Bot(token=settings.bot.token)

    dp = Dispatcher()
    dp.include_router(admin_router)
    dp.include_router(user_router)


    await dp.start_polling(bot)


if __name__ == '__main__':
    import asyncio

    asyncio.run(main())
