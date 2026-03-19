from aiogram import Router, types
from aiogram.filters.command import Command, CommandStart
from database.connection import insert_user


router = Router()

@router.message(CommandStart())
async def handle_start(message: types.Message):
    username = message.from_user.username
    chat_id = message.chat.id

    insert_user(username, chat_id)

    await message.answer('Добро пожаловать в бот reyzi.bot')

@router.message(Command('about'))
async def handle_about(message: types.Message):
    await message.answer('Данный бот очень крутой и несет информативный характер создал'
                          ' его очень крутой чувак')



@router.message(Command('help'))
async def handle_help(message: types.Message):
    await message.answer('телеграмм user разработчика для связи: @Messageinbloodd')

