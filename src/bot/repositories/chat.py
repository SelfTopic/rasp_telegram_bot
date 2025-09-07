from sqlalchemy import update, select
from .base import Repository 
from src.database.models import Chat
from sqlalchemy.dialects.sqlite import insert
from typing import Optional

class ChatRepository(Repository):

    async def upsert(
        self, 
        telegram_id: int, 
        group_name: Optional[str]
    ) -> Chat:
        
        stmt = insert(Chat).values(
            telegram_id=telegram_id,
            group_name=group_name    
        ).on_conflict_do_update(
            index_elements=["telegram_id"],
            set_={
                "group_name": group_name    
            }    
        ).returning(Chat)

        chat = await self.session.scalar(stmt)

        if not chat:
            raise ValueError("Chat not found in database")
        
        return chat
    
    async def set_group(
        self,
        telegram_id: int,
        group_name: str
    ) -> Optional[Chat]: 
        
        stmt = update(Chat)\
            .filter(Chat.telegram_id == telegram_id)\
            .values(group_name=group_name)\
            .returning(Chat)
        
        chat = await self.session.scalar(stmt)

        return chat
    
    async def get_group(self, telegram_id: int) -> Optional[Chat]:

        stmt = select(Chat)\
            .filter(Chat.telegram_id == telegram_id)\
            .limit(1)
        
        chat = await self.session.scalar(stmt)

        return chat