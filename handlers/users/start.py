from aiogram import types, filters, Router
router = Router()


r = Router()
n=0
@r.message(filters.CommandStart(deep_link=True))
async def hello(msg: types.Message, command: types.BotCommand):
    global n

    n+=1
    await msg.answer(f"Hello {command.args} kanalidan keldiz\nsiz {n} obunachisiz")