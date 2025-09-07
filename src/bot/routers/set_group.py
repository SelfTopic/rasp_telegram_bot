from aiogram import Router 
from aiogram.filters import Command, CommandObject
from aiogram.types import Message
from src.bot.services import ChatService, ApiService

router = Router(name=__name__)

@router.message(Command("set_group"))
async def set_group_handle(
    message: Message,
    chat_service: ChatService,
    api_service: ApiService,
    command: CommandObject
):

    chat = await chat_service\
        .get_chat(telegeram_id=message.chat.id)
    
    if not command.args:
        await message.answer("Вы не указали название своей группы. Пожалуйста, используйте эту команду как /set_group group, например /set_group Б735")
        return None 
    
    group = command.args.split()[0]
    
    is_valid_group = api_service.is_valid_group(group)

    if not is_valid_group:
        await message.answer(f"Извините, но я не нашел группу {group} на сайте ВСГУТУ. Пожалуйста, проверьте правильность написания вашей группы. ")
        return None 
    
    if not chat:
        chat = await chat_service.upsert(
            telegram_id=message.chat.id, 
            group_name=group 
        )

        await message.answer(f"Этот чат успешно настроен на мониторинг расписания группы {group}. Пожалуйста, используйте команды /tod или /tom, чтобы проверить работоспособность бота.")

        return None 
    
    await chat_service.set_group(
        telegram_id=message.chat.id, 
        group_name=group 
    )

    await message.answer(f"Этот чат успешно настроен на мониторинг расписания группы {group}. Пожалуйста, используйте команды /tod или /tom, чтобы проверить работоспособность бота.")
