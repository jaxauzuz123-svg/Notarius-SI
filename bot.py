"""
Notarius-SI: Telegram Bot Interface
Provides quick access to notarial fee estimates, tax rules, and legal due diligence checklists.

Usage:
    export BOT_TOKEN="your_telegram_bot_token"
    python bot.py
"""

import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

from calculator import calculate_poa_fee, calculate_real_estate_fee
from checklist import get_checklist
from tax_calculator import calculate_gift_tax

logging.basicConfig(level=logging.INFO)

dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(message: types.Message) -> None:
    text = (
        "Assalomu alaykum! Welcome to **Notarius-SI**.\n\n"
        "Available commands:\n"
        "/poa — Power of Attorney (Ishonchnoma) fee estimate\n"
        "/realestate — Real estate sale duty estimate (100 sq.m example)\n"
        "/gift — Gift agreement (Hadya) tax info\n"
        "/checklist — Real estate buyer due diligence checklist"
    )
    await message.answer(text, parse_mode="Markdown")


@dp.message(Command("poa"))
async def cmd_poa(message: types.Message) -> None:
    rel = calculate_poa_fee(is_close_relative=True)
    other = calculate_poa_fee(is_close_relative=False)
    text = (
        f"📄 **{rel['action']}**\n"
        f"• Close relative: `{rel['estimated_duty_uzs']:,} UZS`\n"
        f"• Other person: `{other['estimated_duty_uzs']:,} UZS`\n"
        f"_(Based on BHM: {rel['bhm_used']:,} UZS)_"
    )
    await message.answer(text, parse_mode="Markdown")


@dp.message(Command("realestate"))
async def cmd_real_estate(message: types.Message) -> None:
    res = calculate_real_estate_fee(area_sqm=85.0, is_tashkent_or_regional_center=True)
    text = (
        f"🏠 **{res['action']}** (up to 100 sq.m, regional center)\n"
        f"• Estimated state duty: `{res['estimated_duty_uzs']:,} UZS`"
    )
    await message.answer(text, parse_mode="Markdown")


@dp.message(Command("gift"))
async def cmd_gift(message: types.Message) -> None:
    rel = calculate_gift_tax(property_value_uzs=500_000_000, is_close_relative=True)
    text = (
        "🎁 **Gift Agreement (Hadya) Tax**\n"
        f"• Close relatives: `{rel['tax_rate_percent']}%` — {rel['note']}\n"
        "• Non-relatives: `12%` of property value (for residents)."
    )
    await message.answer(text, parse_mode="Markdown")


@dp.message(Command("checklist"))
async def cmd_checklist(message: types.Message) -> None:
    items = get_checklist("real_estate_purchase")
    lines = ["✅ **Real Estate Purchase Due Diligence Checklist:**\n"]
    for idx, item in enumerate(items, start=1):
        lines.append(f"{idx}. {item}")
    await message.answer("\n".join(lines), parse_mode="Markdown")


async def main() -> None:
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise ValueError("BOT_TOKEN environment variable is not set.")
    bot = Bot(token=token)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
