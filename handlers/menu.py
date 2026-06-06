from aiogram import Router, F
from aiogram.types import Message   
from aiogram.filters import Command, CommandStart
from keyboards.menu import menu_keyboard


router = Router()

@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer("Привет! Я бот, который поможет тебе с различными задачами. Чем я могу помочь тебе сегодня?", reply_markup=menu_keyboard())


@router.callback_query(F.data.startswith("menu:"))
async def menu_callback(cb: CallbackQuery):
    action = cb.data.split(":")[1]
    if action == "profile":
        await cb.answer("Здесь будет информация про мой профиле.", show_alert=True)
    elif action == "request":
        # await cb.answer()                         
        await cb.message.edit_text("Здесь ты можешь оставить заявку.")
    else:
        await cb.answer("Неизвестная команда. Пожалуйста, выбери одну из доступных опций.")

@router.message(Command("help"))
async def help_command(message: Message):
    help_text = (
        "Вот список доступных команд:\n"
        "/start - начать общение с ботом\n"
        "/help - показать это сообщение\n"
    )
    await message.answer(help_text)