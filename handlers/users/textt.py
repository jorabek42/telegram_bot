from aiogram import types, filters, Router, F
rt = Router()
@rt.inline_query()
async def inline_hand(inline: types.InlineQuery):
    msg = inline.query
    results= [
        types.InlineQueryResultArticle(
            id="1",
            title="kichik harflar",
            description="barcha harflarni kichik qilish",
            input_message_content=types.InputTextMessageContent(
                message_text=msg.lower(),
            )
        ),
        types.InlineQueryResultArticle(
            id="31",
            title="bosh harfi a yoki A",
            description="tekshiradi",
            input_message_content=types.InputTextMessageContent(
                message_text=str(msg.startswith(("a", "A"))),
            )
        ),
    ]
    await inline.answer(results=results, cache_time=1, is_personal=True)
