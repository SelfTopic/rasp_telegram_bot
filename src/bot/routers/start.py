from aiogram import Router 
from aiogram.filters import CommandStart
from aiogram.types import Message
from src.bot.services import ChatService

router = Router(name=__name__)

@router.message(CommandStart(deep_link=False))
async def start_handle(
    message: Message,
    chat_service: ChatService
):
    
    result_text = f"""Привет. Я - бот для просмотра расписания ВСГУТУ всех групп и курсов. ]

Используйте команды /tod, чтобы узнать сегодняшнее расписание или /tom, чтобы узнать завтрашнее.\n\n"""

    chat = await chat_service\
        .get_chat(telegeram_id=message.chat.id)
    
    if not chat:
        result_text += "Этот чат всё ещё не зарегитсрирован в моей базе данных. Используйте команду /set_group <навзвание вашей группы>, чтобы я знал какое расписание вам нужно. Пример: /set_group Б735"

    await message.answer(result_text)