from aiogram import types, filters, Router
rt = Router()

# @rt.message()
# async def start(msg: types.Message):
#     print(msg.photo[-1].file_id)

@rt.inline_query()
async def inline_hand(inline: types.InlineQuery):
    msg = inline.query
    results = [
        types.InlineQueryResultPhoto(
            id="1",
            photo_url="AgACAgIAAxkBAAI-0WsOXA4pfe7uYnGT9t1vS85YFi4fAALSIWsbMHtwSLY_cYcpNjOUAQADAgADeAADPQQ",
            thumbnail_url="AgACAgIAAxkBAAI-0WsOXA4pfe7uYnGT9t1vS85YFi4fAALSIWsbMHtwSLY_cYcpNjOUAQADAgADeAADPQQ",
            title="Banana",
            description="bu rasm juda zo'r",
            caption="abdujamilning banani",
        ),
        types.InlineQueryResultPhoto(
            id="2",
            photo_url="AgACAgIAAxkBAAI-0msOXFSl2_6D4ekekQABpD4EYFnv-wAC0yFrGzB7cEh8N6Q4W1eV0gEAAwIAA3gAAz0E",
            thumbnail_url="AgACAgIAAxkBAAI-1GsOXHxvjFLPRu5Li6HEe-zQjzEWAALUIWsbMHtwSOifUXezxf_VAQADAgADeAADPQQ",
            title="Anor",
            description="bu rasm juda nordon",
            caption="jo'rabekni anori",
        )
    ]
    await inline.answer(results=results, cache_time=1, is_personal=True)
