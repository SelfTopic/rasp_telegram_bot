from aiogram import Dispatcher

from .start import router as StartRouter 
from .schedule import router as ScheduleRouter 
from .set_group import router as SetRouter

def include(dp: Dispatcher):

    dp.include_routers(
        StartRouter,
        ScheduleRouter,
        SetRouter
    )