from aiogram import types, filters, Router, Bot, F
from aiogram.utils.keyboard import InlineKeyboardBuilder
from config.settings import PROVIDER_TOKEN

rt = Router()

PRODUCTS = {
    "vip_month": {
        "title": "VIP Obuna (1 oy)",
        "description": "Yopiq kanal va qo'shimcha imkoniyatlar",
        "price": 500_000 * 100,
        "in_stock": True,
    },
    "pro_pack": {
        "title": "PRO Paket (2 oy)",
        "description": "Kengaytirilgan funksiyalar to'plami",
        "price": 1_500_000 * 100,
        "in_stock": True,
    },
}


@rt.message(filters.Command("buy"))
async def buy_hand(msg: types.Message):
    kb = InlineKeyboardBuilder()
    for product_id, product in PRODUCTS.items():
        if product["in_stock"]:
            price_uzs = product["price"] // 100
            kb.button(
                text=f"{product['title']} — {price_uzs:,} UZS",
                callback_data=f"buy:{product_id}",
            )
    kb.adjust(1)  # Har bir tugma alohida qatorda chiqadi

    await msg.answer(
        "Qaysi mahsulotni xarid qilmoqchisiz? Tanlang:",
        reply_markup=kb.as_markup(),
    )


@rt.callback_query(F.data.startswith("buy:"))
async def send_product_invoice(call: types.CallbackQuery, bot: Bot):
    product_id = call.data.split(":", 1)[1]
    product = PRODUCTS.get(product_id)

    if not product or not product["in_stock"]:
        await call.answer("Bu mahsulot hozir mavjud emas.", show_alert=True)
        return

    prices = [
        types.LabeledPrice(
            label=product["title"],
            amount=product["price"],
        )
    ]

    await bot.send_invoice(
        chat_id=call.message.chat.id,
        title=product["title"],
        description=product["description"],
        payload=product_id,
        provider_token=PROVIDER_TOKEN,
        currency="UZS",
        prices=prices,
    )
    await call.answer()


@rt.pre_checkout_query()
async def pre_hand(pre_checkout: types.PreCheckoutQuery):
    product_id = pre_checkout.invoice_payload
    product = PRODUCTS.get(product_id)
    if not product or not product["in_stock"]:
        await pre_checkout.answer(
            ok=False,
            error_message="Kechirasiz, bu mahsulot hozir mavjud emas.",
        )
        return
    if pre_checkout.total_amount != product["price"]:
        await pre_checkout.answer(
            ok=False,
            error_message="To'lov summasi noto'g'ri. Qayta urinib ko'ring.",
        )
        return
    await pre_checkout.answer(ok=True)


@rt.message(F.successful_payment)
async def success_hand(msg: types.Message):
    payment = msg.successful_payment
    product_id = payment.invoice_payload
    product = PRODUCTS.get(product_id, {})
    amount_uzs = payment.total_amount // 100
    await msg.answer(
        f"To'lov muvaffaqiyatli yakunlandi!\n"
        f"Mahsulot: {product.get('title', product_id)}\n"
        f"Summa: {amount_uzs:,} {payment.currency}\n"
        f"Telegram to'lov ID: {payment.telegram_payment_charge_id}"
    )