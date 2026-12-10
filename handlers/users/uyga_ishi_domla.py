from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    InlineQueryResultArticle,
    InputTextMessageContent,
)

dp = Router()

CHANNELS = {
    "tv": ("Futbol TV", "https://t.me/futboltv"),
    "py": ("Py Domla", "https://t.me/py_domla"),
    "and": ("@And_admm", "https://t.me/And_admm"),
    "paqildoq": ("Paqildoqlar Peratexnika", "https://t.me/paqildoqlar_peratexnika"),
}


@dp.message(Command("tv"))
async def tv_handler(message: types.Message):
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Futbol TV", switch_inline_query="tv")],
            [InlineKeyboardButton(text="Py Domla", switch_inline_query="py")],
            [InlineKeyboardButton(text="@And_admm", switch_inline_query="and")],
            [InlineKeyboardButton(text="Paqildoqlar Peratexnika", switch_inline_query="paqildoq")],
        ]
    )
    await message.answer(
        "Kontaktlaringizga yuborish uchun kerakli tugmani bosing:",
        reply_markup=keyboard,
    )


@dp.inline_query(F.query.lower().in_(CHANNELS))
async def inline_channel_handler(inline_query: types.InlineQuery):
    key = inline_query.query.lower()
    title, url = CHANNELS[key]
    result = InlineQueryResultArticle(
        id=key,
        title=title,
        description=url,
        input_message_content=InputTextMessageContent(
            message_text=url,
        ),
    )
    await inline_query.answer([result], cache_time=1)