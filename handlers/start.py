from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart
from keyboards.inline import get_main_menu_keyboard

# Create a router for start-related handlers
router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    """
    Handler for the /start command.
    Sends a welcome message with the main menu keyboard.
    """
    welcome_text = (
        f"👋 Hello, {message.from_user.first_name}!\n\n"
        "Welcome to my portfolio bot. I'm a software developer. "
        "Use the menu below to learn more about me and my work."
    )
    
    await message.answer(
        text=welcome_text,
        reply_markup=get_main_menu_keyboard()
    )
