from aiogram import types, filters, Router

ro = Router()

@ro.message(filters.Command("fromid"))
async def test(msg: types.Message):
    n = f"id: {msg.from_user.id}\n"
    n += f"ism: {msg.from_user.first_name}\n"

    familya = msg.from_user.last_name

    if familya is None:
        familya = "mavjud emas"

    n += f"familya: {familya}\n"
    n += f"username: {msg.from_user.username}\n"

    await msg.reply(n)
