from aiogram import BaseMiddleware 
from typing import Callable, Awaitable, Dict, Any
from aiogram.types import TelegramObject, Message
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from src.bot.services import ApiService, ChatService 
from src.bot.repositories import ChatRepository

import logging 

logger = logging.getLogger(__name__)

class DependencyMiddleware(BaseMiddleware):

    def __init__(self, session: async_sessionmaker[AsyncSession]) -> None:
        logger.debug("Dependency Middleware initialize")
        self.session = session

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any]
    ) -> None:
        
        async with self.session() as async_session:
            
            try:
                chat_repository = ChatRepository(async_session)

                api_service = ApiService()
                chat_service = ChatService(chat_repository)

                data['api_service'] = api_service
                data['chat_service'] = chat_service

                await handler(event, data)

                await async_session.commit()
            
            except Exception as e:
                logger.error(f"Error: {e}")
                await async_session.rollback()
                raise
