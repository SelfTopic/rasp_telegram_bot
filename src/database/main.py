from os import environ

from dotenv import load_dotenv
from sqlalchemy import URL
from sqlalchemy.ext.asyncio import (
    async_sessionmaker, 
    create_async_engine, 
    AsyncEngine
)

from .models import BaseModel

load_dotenv()


url = "sqlite+aiosqlite:///database.db"
engine = create_async_engine(url=url, echo=False)
session_factory = async_sessionmaker(engine)


async def flush_database(engine: AsyncEngine):
    async with engine.begin() as conn:
        await conn.run_sync(BaseModel.metadata.drop_all)
        await conn.run_sync(BaseModel.metadata.create_all)