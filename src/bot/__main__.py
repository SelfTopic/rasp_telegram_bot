from aiogram import Bot, Dispatcher
from .config import config 

from .middlewares import DependencyMiddleware

from .routers import include 
from src.database import engine, session_factory, flush_database

import logging
import asyncio

logging.basicConfig(
    level=logging.DEBUG, 
    format="%(asctime)s %(levelname)s: %(message)s",
    filename="logs.log"
)

async def main():

    bot = Bot(token=config.BOT_TOKEN)

    depen = DependencyMiddleware(session_factory)

    dp = Dispatcher()

    dp.message.middleware(depen)
    include(dp)
    # await flush_database(engine=engine)
    await dp.start_polling(bot)

asyncio.run(main())