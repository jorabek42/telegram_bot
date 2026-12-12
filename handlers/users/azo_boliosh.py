from aiogram import Router, filters, types, Bot
majburiy = [
    "@salom23754",
    "-1003124639982"
]
rt = Router()
@rt.message()
async def start(msg: types.Message, bot: Bot):
    holat = []
    azobolmagankanal = []
    for i in majburiy:
        user = await bot.get_chat_member(chat_id=i, user_id=msg.from_user.id)
        if user.status in ["kicked", "left"]:
            holat.append(user)
    print(holat)
    if holat:
        await msg.answer("barcha kanallarga obuna bo'ling")
        n = "https://t.me/salom23754\n"
        n += f"https://t.me/py_domla"
        await msg.answer(n)
        return
    else:
        await msg.answer("xush kelibsiz, xurmatli foydalanuvchi")
