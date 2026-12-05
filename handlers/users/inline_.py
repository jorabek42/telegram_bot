from aiogram import types, filters, Router
from keyboards.test_inline import test_inline
rt = Router()
@rt.message(filters.Command("inline"))
async def inline_handler(msg: types.Message):
    await msg.answer("mana senga inline tugmalar", reply_markup=test_inline())

@rt.callback_query()
async def callback_query_handler(call: types.CallbackQuery):
    await call.answer("yaxshi")
    await call.answer("qales")
