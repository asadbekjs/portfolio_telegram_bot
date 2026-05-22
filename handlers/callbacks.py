from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from keyboards.inline import get_main_menu_keyboard, get_contact_keyboard, get_back_keyboard
from states.contact import ContactForm

# Create a router for callback queries
router = Router()

@router.callback_query(F.data == "about")
async def process_about_callback(callback: CallbackQuery):
    """Handles the 'About Me' button click."""
    about_text = (
        "👨‍💻 *About Me*\n\n"
        "I am a passionate Python Developer with experience in building scalable backend services, "
        "automation scripts, and Telegram bots.\n\n"
        "I love solving complex problems and continuously learning new technologies. "
        "When I'm not coding, you can find me reading tech blogs or contributing to open-source projects."
    )
    
    # Edit the message text and change the keyboard to just a 'Back' button
    await callback.message.edit_text(
        text=about_text,
        reply_markup=get_back_keyboard(),
        parse_mode="Markdown"
    )
    # Answer the callback query to remove the loading state on the button
    await callback.answer()

@router.callback_query(F.data == "skills")
async def process_skills_callback(callback: CallbackQuery):
    """Handles the 'Skills' button click."""
    skills_text = (
        "🛠 *My Skills*\n\n"
        "Here are some of the technologies I work with:\n"
        "🔹 *Languages:* Python, JavaScript, SQL\n"
        "🔹 *Frameworks:* aiogram, FastAPI, Django, React\n"
        "🔹 *Tools:* Docker, Git, Linux\n"
        "🔹 *Databases:* PostgreSQL, Redis, MongoDB"
    )
    
    await callback.message.edit_text(
        text=skills_text,
        reply_markup=get_back_keyboard(),
        parse_mode="Markdown"
    )
    await callback.answer()

@router.callback_query(F.data == "projects")
async def process_projects_callback(callback: CallbackQuery):
    """Handles the 'Projects' button click."""
    projects_text = (
        "🚀 *My Projects*\n\n"
        "1️⃣ *Portfolio Bot*\n"
        "A Telegram bot built with aiogram 3.x to showcase my portfolio and skills.\n\n"
        "2️⃣ *E-commerce API*\n"
        "A robust REST API built with FastAPI and PostgreSQL for an online store.\n\n"
        "3️⃣ *Task Manager CLI*\n"
        "A command-line tool written in Python to help manage daily tasks efficiently."
    )
    
    await callback.message.edit_text(
        text=projects_text,
        reply_markup=get_back_keyboard(),
        parse_mode="Markdown"
    )
    await callback.answer()

@router.callback_query(F.data == "contact")
async def process_contact_callback(callback: CallbackQuery):
    """Handles the 'Contact' button click."""
    contact_text = (
        "📬 *Contact Information*\n\n"
        "Feel free to reach out to me for collaboration or inquiries!\n\n"
        "📧 *Email:* yourmail@example.com\n"
        "🐙 *GitHub:* github.com/yourusername\n\n"
        "You can also use the buttons below to connect directly:"
    )
    
    # Use the specific contact keyboard that includes URL buttons
    await callback.message.edit_text(
        text=contact_text,
        reply_markup=get_contact_keyboard(),
        parse_mode="Markdown"
    )
    await callback.answer()

@router.callback_query(F.data == "leave_message")
async def process_leave_message_callback(callback: CallbackQuery, state: FSMContext):
    """Handles the 'Leave a Message' button click."""
    await callback.message.edit_text(
        text="📝 *Please type your message:*\n\n(Send any text message below)",
        parse_mode="Markdown"
    )
    # Set the state to waiting for message
    await state.set_state(ContactForm.waiting_for_message)
    await callback.answer()

@router.callback_query(F.data == "back_to_menu")
async def process_back_callback(callback: CallbackQuery):
    """Handles the 'Back to Menu' button click."""
    welcome_text = (
        f"👋 Hello again, {callback.from_user.first_name}!\n\n"
        "Welcome to my portfolio bot. I'm a software developer. "
        "Use the menu below to learn more about me and my work."
    )
    
    await callback.message.edit_text(
        text=welcome_text,
        reply_markup=get_main_menu_keyboard()
    )
    await callback.answer()
