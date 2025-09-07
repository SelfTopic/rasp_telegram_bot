from aiogram import Router 
from aiogram.filters import Command
from aiogram.types import Message, BufferedInputFile
from src.bot.services import ChatService, ApiService

router = Router(name=__name__)

@router.message(Command("tod"))
async def today_chedule_hande(
    message: Message,
    chat_service: ChatService,
    api_service: ApiService
):
    
    chat = await chat_service\
        .get_chat(telegeram_id=message.chat.id)
    
    if not chat or not chat.group_name:
        await message.answer("Этот чат всё ещё не зарегестрирован в моей базе данных или не настроена группа, для которой я должен искать расписание. Пожалуйста, используйте команду /set_group")

        return None 
    
    photo_bytes= api_service.get_today_image(chat.group_name)

    if not photo_bytes:
        await message.answer("Ну.. Либо короче расписания нет, потому что выходные или праздники, потому что на сайте я расписания не нашел. Либо мой разраб даун и я криво искал. Короче... расписания нет")
        return None 

    photo = BufferedInputFile(photo_bytes, filename=f"today_{chat.group_name}.png")

    await message.answer_photo(photo, caption=f"Расписание на сегодня для группы {chat.group_name}")

@router.message(Command("tom"))
async def tommorow_schedule_handle(
    message: Message,
    chat_service: ChatService,
    api_service: ApiService
):
    
    chat = await chat_service\
        .get_chat(telegeram_id=message.chat.id)
    
    if not chat or not chat.group_name:
        await message.answer("Этот чат всё ещё не зарегестрирован в моей базе данных или не настроена группа, для которой я должен искать расписание. Пожалуйста, используйте команду /set_group")

        return None 
    
    photo_bytes = api_service.get_tomorrow_image(chat.group_name)

    if not photo_bytes:
        await message.answer("Ну.. Либо короче расписания нет, потому что выходные или праздники, потому что на сайте я расписания не нашел. Либо мой разраб даун и я криво искал. Короче... расписания нет")
        return None 


    photo = BufferedInputFile(photo_bytes, filename=f"tommorow_{chat.group_name}.png")

    await message.answer_photo(photo, caption=f"Расписание на завтра для группы {chat.group_name}")