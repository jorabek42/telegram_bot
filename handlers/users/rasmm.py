from aiogram import types, filters, Router, F
rt = Router()
@rt.inline_query(F.query == "rasm")
async def inline_hand(inline: types.InlineQuery):
    results= [
        types.InlineQueryResultPhoto(
            id="1",
            photo_url="AgACAgIAAxkBAAI-0WsOXA4pfe7uYnGT9t1vS85YFi4fAALSIWsbMHtwSLY_cYcpNjOUAQADAgADeAADPQQ",
            thumbnail_url="AgACAgIAAxkBAAI-0WsOXA4pfe7uYnGT9t1vS85YFi4fAALSIWsbMHtwSLY_cYcpNjOUAQADAgADeAADPQQ",
            title="Banana",
            description="bu rasm juda zo'r",
            caption="photo test 1",
        ),
    ]
    await inline.answer(results=results, cache_time=1, is_personal=True)
