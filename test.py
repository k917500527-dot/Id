import asyncio
from aiogram import Dispatcher,Bot
from config.settings import BOT_TOKEN
from handlers.users.help2 import ro
from handlers.users.help import router
from handlers.users.start import r
dp = Dispatcher()

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp.include_router(router)
    dp.include_router(ro)
    dp.include_router(r)
    await dp.start_polling(bot)


if __name__ == "__main__":
    print("Starting bot...")
    asyncio.run(main())