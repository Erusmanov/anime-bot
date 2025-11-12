import asyncio
from typing import List

from create_bot import dp, bot, scheduler
from database.models import User
from middlewares.scheduler_middleware import SchedulerMiddleware
from aiogram import F
from aiogram.types import BotCommand, BotCommandScopeAllPrivateChats
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from middlewares.db import DataBaseSession
from database.engine import create_db, drop_db, session_maker
from database.orm_query import (
    orm_get_all_users, orm_update_user_battle_coin, orm_update_users_rating, orm_get_top_users
)
from handlers.user_private import user_router
from handlers.admin_private import admin_router 
from handlers.battle import battle_router


dp.include_router(admin_router)
dp.include_router(user_router)
dp.include_router(battle_router)


private = [
    BotCommand(command="start", description="Старт"),
    BotCommand(command="cancel", description="Отмена"),
    BotCommand(command="admin", description="Управление картами"),
]
admin = [
    BotCommand(command="cancel", description="Отмена"),
]


@dp.message(Command('cancel'))
async def cancel_cmd(mess: Message, state: FSMContext):
    await state.clear()


@dp.message(Command('creator'))
async def creator_cmd(mess: Message):
    if mess.from_user.id == 5214420192:
        await mess.answer('<b>Здравствуй, мой повелитель!</b>')


async def resetting_rating():
    async with session_maker() as session:
        await orm_update_users_rating(session)


async def reward_top_users():
    async with session_maker() as session:
        # Находим топ-10 пользователей по рейтингу
        top_users: list[User] = await orm_get_top_users(session, 10)
        text = "<b>Топ-10 этого месяца</b>\n"

        for i, user in enumerate(top_users):
            text += f"\n{i+1}) Никнейм: {user.nickname}, Рейтинг: {user.rating} - 100 battlecoin"
            await orm_update_user_battle_coin(session, user.user_id, 100)
            await bot.send_message(user.user_id, f"Ваша награда за участвие в битвах - 100 battlecoin")
        
        users: list[User] = await orm_get_all_users(session)
        for user in users:
            await bot.send_message(user.user_id, text)
        

async def on_startup():
    run = False
    if run:
        await drop_db()
    await create_db()
    print("------------------БОТ ЗАРАБОТАЛ------------------")
    # scheduler.add_job(reward_top_users, trigger='interval', minutes=5)
    # scheduler.add_job(resetting_rating, trigger='interval', minutes=15)
    scheduler.add_job(reward_top_users, trigger='interval', days=30)
    scheduler.add_job(resetting_rating, trigger='interval', days=90)

    scheduler.start()
    dp.update.middleware(SchedulerMiddleware(scheduler))


async def main():
    dp.startup.register(on_startup)
    dp.update.middleware(DataBaseSession(session_pool=session_maker))

    await bot.delete_webhook(drop_pending_updates=True)
    await bot.set_my_commands(commands=private, scope=BotCommandScopeAllPrivateChats())
    await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("------------------ОТКЛЮЧЕНИЕ БОТА------------------")
