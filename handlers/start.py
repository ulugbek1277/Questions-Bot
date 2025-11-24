from aiogram import Router, F, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from utils.db import get_or_create_user, init_db
import os

router = Router()

@router.message(CommandStart())
async def start_handler(message: types.Message):
    """Bot boshlanishining handler"""
    await init_db()
    
    user_id = message.from_user.id
    username = message.from_user.username or "Nomanoma"
    full_name = message.from_user.full_name or "Odam"
    
    await get_or_create_user(user_id, username, full_name)
    
    welcome_text = f"""<b>Salom {full_name} 👋</b>

Men mantiqiy o'yin botiman! Meni orqali qiziqarli masalalarni yechishingiz mumkin, ballar to'plashingiz va leaderboard'da joyingizni bilib olishingiz mumkin.

Keling, boshlaylik!"""
    
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="▶️ O'yin boshlash", callback_data="start_game")],
            [InlineKeyboardButton(text="🎯 Kunlik masala", callback_data="daily_challenge")],
            [InlineKeyboardButton(text="🏆 Leaderboard", callback_data="show_leaderboard")],
            [InlineKeyboardButton(text="📊 Mening statistika", callback_data="show_stats")],
            [InlineKeyboardButton(text="❓ Yordam", callback_data="show_help")]
        ]
    )
    
    await message.answer(welcome_text, reply_markup=keyboard, parse_mode="HTML")

@router.callback_query(F.data == "show_help")
async def help_handler(query: types.CallbackQuery):
    """Yordam butonu"""
    help_text = """<b>📖 Yordam va O'yin Qoidalari</b>

<b>O'yin Qoidalari:</b>
• Har bir savolga 4 ta javob variantidan birini tanlang
• To'g'ri javob uchun 10 балл olasiz
• Hint ishlatish -2 балл kutadi
• Har bir savoldan faqat bir marta ballar olishingiz mumkin

<b>O'yin Turlari:</b>
1️⃣ <b>Oddiy O'yin</b> - Random masalalarni yeching
2️⃣ <b>Kunlik Masala</b> - Har kuni yangi maxsus masala
3️⃣ <b>Leaderboard</b> - Eng yaxshi o'ynaychilari ko'ring

<b>Hint:</b>
• 🟢 Hint tugmasi - Savolga yordam olishingiz uchun
• Har hint -2 балл qiymati bor

<b>Ballar:</b>
• To'g'ri javob: +10
• Hint qo'llash: -2
• Noto'g'ri javob: 0

Omad tilayman! 🍀"""
    
    await query.message.edit_text(help_text, parse_mode="HTML")
    await query.answer()

@router.callback_query(F.data == "back_menu")
async def back_to_menu(query: types.CallbackQuery):
    """Asosiy menyuga qaytish"""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="▶️ O'yin boshlash", callback_data="start_game")],
            [InlineKeyboardButton(text="🎯 Kunlik masala", callback_data="daily_challenge")],
            [InlineKeyboardButton(text="🏆 Leaderboard", callback_data="show_leaderboard")],
            [InlineKeyboardButton(text="📊 Mening statistika", callback_data="show_stats")],
            [InlineKeyboardButton(text="❓ Yordam", callback_data="show_help")]
        ]
    )
    
    await query.message.edit_text("<b>Asosiy Menyu</b>\n\nNima qilmoqchisiz?", 
                                   reply_markup=keyboard, parse_mode="HTML")
    await query.answer()
