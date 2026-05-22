from aiogram import Router, F, Bot
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states.contact import ContactForm
from config.config import ADMIN_ID

# Create a router for handling direct text messages
router = Router()

@router.message(ContactForm.waiting_for_message, F.text)
async def process_user_message(message: Message, state: FSMContext, bot: Bot):
    """
    Handles the user's message input when they are in the 'waiting_for_message' state.
    Forwards the text to the admin and sends a confirmation.
    """
    # Clear the state so the user can use the bot normally again
    await state.clear()
    
    # Try sending to the admin
    if ADMIN_ID and ADMIN_ID != "your_admin_id_here":
        try:
            user_info = (
                f"📩 *New Message from Portfolio Bot*\n\n"
                f"👤 *Name:* {message.from_user.full_name}\n"
                f"🆔 *ID:* `{message.from_user.id}`\n"
            )
            if message.from_user.username:
                user_info += f"🔗 *Username:* @{message.from_user.username}\n"
                
            user_info += f"\n📝 *Message:*\n{message.text}"
            
            await bot.send_message(
                chat_id=ADMIN_ID,
                text=user_info,
                parse_mode="Markdown"
            )
            
            # Send success confirmation to user
            await message.answer("✅ Your message has been sent successfully.")
        except Exception as e:
            # If sending to admin fails (e.g. wrong ID or bot blocked)
            await message.answer("❌ Sorry, there was an error sending your message. Please try again later.")
            print(f"Error forwarding message to admin: {e}")
    else:
        # If ADMIN_ID is not configured
        await message.answer("⚠️ The bot administrator hasn't configured their Contact ID yet. Your message could not be delivered.")
