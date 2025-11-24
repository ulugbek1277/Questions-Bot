from aiogram import Router, F, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from utils.db import get_leaderboard, get_user_stats
from utils.helpers import format_leaderboard, format_user_stats

router = Router()

@router.callback_query(F.data == "show_leaderboard")
async def show_leaderboard(query: types.CallbackQuery):
    """Leaderboard'ni ko'rsatadi va yangilaydi"""
    try:
        leaderboard = await get_leaderboard(10)
        
        if not leaderboard:
            text = "📊 Leaderboard hali bo'sh. Masalalarni yechib, ballar to'plang!"
        else:
            text = format_leaderboard(leaderboard)
        
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back_menu")],
                [InlineKeyboardButton(text="🔄 Yangilash", callback_data="show_leaderboard")]
            ]
        )
        
        await query.answer("Leaderboard yangilanmoqda...")
        await query.message.edit_text(text, reply_markup=keyboard, parse_mode="HTML")
    except Exception as e:
        await query.answer(f"Xato: {str(e)}", show_alert=True)

@router.callback_query(F.data == "show_stats")
async def show_stats(query: types.CallbackQuery):
    """Foydalanuvchi statistikasini ko'rsatadi"""
    try:
        user_id = query.from_user.id
        
        stats = await get_user_stats(user_id)
        text = format_user_stats(stats)
        
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[
                [InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back_menu")],
                [InlineKeyboardButton(text="🔄 Yangilash", callback_data="show_stats")]
            ]
        )
        
        await query.answer("Statistika yangilanmoqda...")
        await query.message.edit_text(text, reply_markup=keyboard, parse_mode="HTML")
    except Exception as e:
        await query.answer(f"Xato: {str(e)}", show_alert=True)