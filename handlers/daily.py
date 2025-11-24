from aiogram import Router, F, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from utils.db import check_daily_completed, mark_daily_completed, add_points, record_answer
from utils.questions import get_daily_question, verify_answer
from utils.helpers import get_difficulty_emoji, get_category_emoji

router = Router()

user_daily_games = {}

@router.callback_query(F.data == "daily_challenge")
async def daily_challenge(query: types.CallbackQuery):
    """Kunlik masala handler"""
    user_id = query.from_user.id
    
    # Kunlik masalani tekshirish
    is_completed = await check_daily_completed(user_id)
    
    if is_completed:
        text = """🎯 <b>Kunlik Masala</b>

✅ Siz bugun kunlik masalani allaqachon yechib bo'ldingiz!

Ertaga yangi masala kutib turibdi. 😊"""
        keyboard = InlineKeyboardMarkup(
            inline_keyboard=[[InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back_menu")]]
        )
        await query.message.edit_text(text, reply_markup=keyboard, parse_mode="HTML")
        await query.answer()
        return
    
    # Kunlik masalani olish
    question = await get_daily_question()
    
    # O'yin holatini saqlash
    user_daily_games[user_id] = {
        "question_id": question["id"],
        "question": question,
        "is_daily": True
    }
    
    # Masalani ko'rsatish
    await display_daily_question(query, question)
    await query.answer()

async def display_daily_question(query: types.CallbackQuery, question: dict):
    """Kunlik masalani ko'rsatadi"""
    difficulty_emoji = get_difficulty_emoji(question["difficulty"])
    category_emoji = get_category_emoji(question["category"])
    
    text = f"""🎯 <b>Kunlik Masala</b>

{category_emoji} <b>{question['question']}</b>

{difficulty_emoji}

Bugun uchun maxsus masala! To'g'ri javobga +15 балл olishingiz mumkin."""
    
    buttons = []
    for idx, option in enumerate(question["options"]):
        letter = chr(65 + idx)
        buttons.append([InlineKeyboardButton(
            text=f"{letter}) {option}",
            callback_data=f"daily_answer_{idx}"
        )])
    
    buttons.append([InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back_menu")])
    
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    
    await query.message.edit_text(text, reply_markup=keyboard, parse_mode="HTML")

@router.callback_query(F.data.startswith("daily_answer_"))
async def answer_daily_question(query: types.CallbackQuery):
    """Kunlik masalaga javob handler"""
    user_id = query.from_user.id
    answer_index = int(query.data.split("_")[2])
    
    if user_id not in user_daily_games:
        await query.answer("❌ O'yin topilmadi.", show_alert=True)
        return
    
    game = user_daily_games[user_id]
    question = game["question"]
    
    # Javobni tekshirish
    is_correct = await verify_answer(question, answer_index)
    
    # Kunlik masalani tugatilgan deb belgilash
    await mark_daily_completed(user_id, question["id"])
    
    # Ballarni hisoblash (kunlik uchun +15)
    points = 15 if is_correct else 0
    
    # Recordga saqlash
    await record_answer(user_id, question["id"], is_correct, points)
    
    if is_correct:
        await add_points(user_id, points)
        text = f"""✅ <b>Kunlik Masala Yechildi!</b>

Siz <b>+{points} балл</b> oldingiz! 🎉🎊

Javob: <b>{question['options'][question['correct']]}</b>

Ertaga yana yangi masala kutib turibdi!"""
    else:
        correct_option = question['options'][question['correct']]
        text = f"""❌ <b>Kunlik Masala</b>

Siz javob berdingiz: <b>{question['options'][answer_index]}</b>
To'g'ri javob: <b>{correct_option}</b>

Yana omad qilinadi! 💪"""
    
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="⬅️ Asosiy menyu", callback_data="back_menu")]]
    )
    
    # O'yin holatini tozalash
    del user_daily_games[user_id]
    
    await query.message.edit_text(text, reply_markup=keyboard, parse_mode="HTML")
    await query.answer()