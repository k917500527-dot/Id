from aiogram import types, filters, Router

router = Router()

@router.message(filters.Command("id"))
async def test(msg: types.Message):
    n = f"id: {msg.chat.id}\n"
    n += f"ism: {msg.chat.first_name}\n"

    familya = msg.chat.last_name

    if familya is None:
        familya = "mavjud emas"

    n += f"familya: {familya}\n"
    n += f"username: {msg.chat.username}\n"

    await msg.reply(n)
