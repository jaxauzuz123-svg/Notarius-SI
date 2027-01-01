"""
Notarius-SI: Interactive Telegram Bot Interface
Supports state duty calculation, notarial document checklists, and AI legal Q&A.
"""

import asyncio
import json
import logging
import os
from pathlib import Path

from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from ai_assistant import ask_legal_ai
from calculator import calculate_poa_fee, calculate_real_estate_fee
from tax_calculator import calculate_gift_tax

logging.basicConfig(level=logging.INFO)
dp = Dispatcher()

DOCS_PATH = Path(__file__).parent / "data" / "notarial_docs.json"


def load_notarial_docs() -> dict:
    with open(DOCS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


class RealEstateCalc(StatesGroup):
    waiting_for_area = State()


def main_menu_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📄 Ishonchnoma boji", callback_data="calc_poa")],
            [InlineKeyboardButton(text="🏠 Uy-joy oldi-sotdi boji", callback_data="calc_realestate")],
            [InlineKeyboardButton(text="🎁 Hadya solig'i", callback_data="calc_gift")],
            [InlineKeyboardButton(text="📋 Kerakli hujjatlar", callback_data="docs_menu")],
        ]
    )


@dp.message(Command("start"))
async def cmd_start(message: types.Message) -> None:
    text = (
        "Assalomu alaykum! **Notarius-SI** botiga xush kelibsiz.\n\n"
        "Quyidagi bo'limlardan birini tanlang yoki AI yuristga savol bering:\n"
        "`/ask <savolingiz>` — Sun'iy intellektdan huquqiy maslahat olish"
    )
    await message.answer(text, reply_markup=main_menu_keyboard(), parse_mode="Markdown")


@dp.callback_query(F.data == "calc_poa")
async def cb_poa(callback: types.CallbackQuery) -> None:
    rel = calculate_poa_fee(is_close_relative=True)
    other = calculate_poa_fee(is_close_relative=False)
    text = (
        f"📄 **{rel['action']}**\n"
        f"• Yaqin qarindoshga: `{rel['estimated_duty_uzs']:,} so'm`\n"
        f"• Boshqa shaxsga: `{other['estimated_duty_uzs']:,} so'm`\n"
        f"_(BHM: {rel['bhm_used']:,} so'm asosida)_"
    )
    await callback.message.answer(text, parse_mode="Markdown")
    await callback.answer()


@dp.callback_query(F.data == "calc_realestate")
async def cb_realestate(callback: types.CallbackQuery, state: FSMContext) -> None:
    await state.set_state(RealEstateCalc.waiting_for_area)
    await callback.message.answer("🏠 Uy-joyning umumiy maydonini (kv.m) raqamda kiriting (masalan: `85`):", parse_mode="Markdown")
    await callback.answer()


@dp.message(RealEstateCalc.waiting_for_area)
async def process_area(message: types.Message, state: FSMContext) -> None:
    try:
        area = float(message.text.replace(",", "."))
        if area <= 0:
            raise ValueError
    except (ValueError, AttributeError):
        await message.answer("Iltimos, to'g'ri musbat raqam kiriting (masalan: `120`).", parse_mode="Markdown")
        return

    center = calculate_real_estate_fee(area_sqm=area, is_tashkent_or_regional_center=True)
    region = calculate_real_estate_fee(area_sqm=area, is_tashkent_or_regional_center=False)
    text = (
        f"🏠 **Uy-joy oldi-sotdi davlat boji ({area} kv.m):**\n"
        f"• Toshkent va viloyat markazlarida: `{center['estimated_duty_uzs']:,} so'm`\n"
        f"• Boshqa tuman/shaharlarda: `{region['estimated_duty_uzs']:,} so'm`"
    )
    await message.answer(text, reply_markup=main_menu_keyboard(), parse_mode="Markdown")
    await state.clear()


@dp.callback_query(F.data == "calc_gift")
async def cb_gift(callback: types.CallbackQuery) -> None:
    rel = calculate_gift_tax(property_value_uzs=500_000_000, is_close_relative=True)
    text = (
        "🎁 **Hadya shartnomasi solig'i:**\n"
        f"• Yaqin qarindoshlar o'rtasida: `{rel['tax_rate_percent']}%` (soliqdan ozod)\n"
        "• Begona shaxslar o'rtasida: `12%` (rezidentlar uchun)."
    )
    await callback.message.answer(text, parse_mode="Markdown")
    await callback.answer()


@dp.callback_query(F.data == "docs_menu")
async def cb_docs_menu(callback: types.CallbackQuery) -> None:
    docs = load_notarial_docs()
    buttons = [
        [InlineKeyboardButton(text=info["title"], callback_data=f"doc:{key}")]
        for key, info in docs.items()
    ]
    kb = InlineKeyboardMarkup(inline_keyboard=buttons)
    await callback.message.answer("📋 Qaysi notarial harakat bo'yicha hujjatlar kerak?", reply_markup=kb)
    await callback.answer()


@dp.callback_query(F.data.startswith("doc:"))
async def cb_doc_detail(callback: types.CallbackQuery) -> None:
    key = callback.data.split(":", 1)[1]
    docs = load_notarial_docs()
    info = docs.get(key)
    if not info:
        await callback.answer("Ma'lumot topilmadi.", show_alert=True)
        return

    items = "\n".join(f"{i}. {doc}" for i, doc in enumerate(info["documents"], 1))
    text = f"📋 **{info['title']}**\n\n{items}\n\n⚖️ _Huquqiy asos: {info['legal_basis']}_"
    await callback.message.answer(text, parse_mode="Markdown")
    await callback.answer()


@dp.message(Command("ask"))
async def cmd_ask(message: types.Message) -> None:
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        await message.answer("Savolingizni `/ask` buyrug'idan keyin yozing.\nMasalan: `/ask Meros qanday rasmiylashtiriladi?`", parse_mode="Markdown")
        return

    wait_msg = await message.answer("⏳ Javob tayyorlanmoqda...")
    answer = await ask_legal_ai(parts[1])
    await wait_msg.edit_text(answer)


async def main() -> None:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise ValueError("BOT_TOKEN environment variable is not set.")
    bot = Bot(token=token)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
