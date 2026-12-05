from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import (
    CopyTextButton,
    SwitchInlineQueryChosenChat,
)
def test_inline():
    b = InlineKeyboardBuilder()
    b.button(
        text="nima gap",
        callback_data="gapir",
    )
    b.button(
        text="youtube",
        url="https://www.youtube.com/watch?v=t_chinm_mLI",
    )
    b.button(
        text="card copy",
        copy_text=CopyTextButton(
            text="9860398046720304"
        ),
    )
    b.button(
        text="ulashish",
        switch_inline_query="futbol tv ulashish",
    )
    b.button(
        text="faqat userga ulashish",
        switch_inline_query_chosen_chat=SwitchInlineQueryChosenChat(
            query="futboltv",
            allow_bot_chats=True,
            allow_channel_chats=True,
        )
    )
    b.adjust(3)
    return b.as_markup()
