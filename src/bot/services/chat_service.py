from .base import Service 
from typing import Optional 
import logging 

logger = logging.getLogger(__name__)

class ChatService(Service):

    async def upsert(
        self, 
        telegram_id: int, 
        group_name: Optional[str] = None
    ):
        
        logger.debug("Method upsert has called")

        chat = await self.chat_repo.upsert(
            telegram_id=telegram_id,
            group_name=group_name    
        )

        logger.debug(f"Response chat object: {chat}")

        return chat 
    
    async def set_group(
        self,
        telegram_id: int,
        group_name: str        
    ):
        
        chat = await self.chat_repo.set_group(
            telegram_id=telegram_id,
            group_name=group_name
        )

        return chat
    
    async def get_chat(self, telegeram_id: int):

        chat = await self.chat_repo\
            .get_group(telegram_id=telegeram_id)

        return chat