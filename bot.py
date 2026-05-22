import asyncio
import logging
from aiogram import Bot, Dispatcher
from config.config import BOT_TOKEN
from handlers import start, callbacks, messages

# Configure logging to see information about what's happening
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

async def main():
    """
    Main entry point for the bot.
    Initializes the bot and dispatcher, then starts polling.
    """
    # Initialize bot with the token
    bot = Bot(token=BOT_TOKEN)
    
    # Initialize the dispatcher
    dp = Dispatcher()
    
    # Register the routers (handlers)
    dp.include_router(start.router)
    dp.include_router(callbacks.router)
    dp.include_router(messages.router)
    
    logger.info("Starting bot polling...")
    
    # Drop any pending updates (optional, useful for development)
    await bot.delete_webhook(drop_pending_updates=True)
    
    # Start long-polling
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f"An error occurred: {e}")
    finally:
        # Graceful shutdown
        await bot.session.close()

if __name__ == "__main__":
    # Ensure proper async execution
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot stopped.")
