from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def get_main_menu_keyboard() -> InlineKeyboardMarkup:
    """Creates the main menu inline keyboard."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="👤 About Me", callback_data="about")],
            [InlineKeyboardButton(text="💻 Skills", callback_data="skills")],
            [InlineKeyboardButton(text="🚀 Projects", callback_data="projects")],
            [InlineKeyboardButton(text="📬 Contact", callback_data="contact")]
        ]
    )
    return keyboard

def get_contact_keyboard() -> InlineKeyboardMarkup:
    """Creates the contact keyboard with URL buttons and a leave message button."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="LinkedIn", url="https://linkedin.com/in/yourprofile"),
                InlineKeyboardButton(text="Telegram", url="https://t.me/yourusername")
            ],
            [InlineKeyboardButton(text="📝 Leave a Message", callback_data="leave_message")],
            [InlineKeyboardButton(text="⬅️ Back to Menu", callback_data="back_to_menu")]
        ]
    )
    return keyboard

def get_back_keyboard() -> InlineKeyboardMarkup:
    """Creates a simple back button keyboard."""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="⬅️ Back to Menu", callback_data="back_to_menu")]
        ]
    )
    return keyboard
