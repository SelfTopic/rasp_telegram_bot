from abc import ABC

from src.bot.repositories import ChatRepository

class Service(ABC):

    def __init__(
        self,
        chat_repo: ChatRepository
    ) -> None:
        
        self.chat_repo = chat_repo