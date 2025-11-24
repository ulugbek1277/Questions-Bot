from aiogram import Router, F, types
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from utils.db import (
    get_user_asked_questions, record_answer, add_points, get_or_create_user
)
from utils.questions import (
    get_random_question, get_question_by_id, verify_answer, get_question_hint
)
from utils.helpers import get_difficulty_emoji, get_category_emoji

router = Router()

# Global o'yin holatini saqlash (test uchun)
user_games = {}

@router.callback_query(F.data == "start_game")
async def start_game(query: types.CallbackQuery):
    """O'yin boshlashni handler"""
    user_id = query.from_user.id
    
    # Foydalanuvchiga oldin berilgan masalalarni oladi
    asked_questions = await get_user_asked_questions(user_id)
    
    # Yangi random masala oladi
    question = await get_random_question(asked_questions)
    
    if not question:
        text = """⚠️ <b>Masalalar tugadi!</b>

Barcha masalalarni yechib bo'ldingiz. Yana bittasi uchun 24 soat kutasiz yoki kunlik masalani yeching."""
        back_btn = InlineKeyboardMarkup(
            inline_keyboard=[[InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back_menu")]]
        )
        await query.message.edit_text(text, reply_markup=back_btn, parse_mode="HTML")
        await query.answer()
        return
    
    # O'yin holatini saqlash
    user_games[user_id] = {
        "question_id": question["id"],
        "question": question,
        "hints_used": 0
    }
    
    # Masalani ko'rsatish
    await display_question(query, question)
    await query.answer()

async def display_question(query: types.CallbackQuery, question: dict):
    """Masalani ko'rsatadi"""
    difficulty_emoji = get_difficulty_emoji(question["difficulty"])
    category_emoji = get_category_emoji(question["category"])
    
    text = f"""{category_emoji} <b>{question['question']}</b>

{difficulty_emoji}
"""
    
    buttons = []
    for idx, option in enumerate(question["options"]):
        letter = chr(65 + idx)  # A, B, C, D
        buttons.append([InlineKeyboardButton(
            text=f"{letter}) {option}",
            callback_data=f"answer_{idx}"
        )])
    
    # Hint va orqaga tugmalar
    buttons.append([
        InlineKeyboardButton(text="💡 Hint", callback_data="use_hint"),
        InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back_menu")
    ])
    
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    
    await query.message.edit_text(text, reply_markup=keyboard, parse_mode="HTML")

@router.callback_query(F.data.startswith("answer_"))
async def answer_question(query: types.CallbackQuery):
    """Foydalanuvchi javob bergan handler"""
    user_id = query.from_user.id
    answer_index = int(query.data.split("_")[1])
    
    if user_id not in user_games:
        await query.answer("❌ O'yin topilmadi. Yangi o'yinda boshlang.", show_alert=True)
        return
    
    game = user_games[user_id]
    question = game["question"]
    
    # Javobni tekshirish
    is_correct = await verify_answer(question, answer_index)
    
    # Ballarni hisoblash
    points = 10 if is_correct else 0
    
    # Ma'lumotlarni bazaga saqlash
    await record_answer(user_id, question["id"], is_correct, points)
    
    if is_correct:
        await add_points(user_id, points)
        text = f"""✅ <b>To'g'ri javob!</b>

Siz <b>+{points} балл</b> oldingiz! 🎉

Javob: <b>{question['options'][question['correct']]}</b>"""
    else:
        correct_option = question['options'][question['correct']]
        text = f"""❌ <b>Noto'g'ri javob!</b>

Siz javob berdingiz: <b>{question['options'][answer_index]}</b>
To'g'ri javob: <b>{correct_option}</b>"""
    
    # Keyingi o'yin tugmasini qo'shish
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="➡️ Keyingi masala", callback_data="start_game")],
            [InlineKeyboardButton(text="⬅️ Asosiy menyu", callback_data="back_menu")]
        ]
    )
    
    # O'yin holatini tozalash
    del user_games[user_id]
    
    await query.message.edit_text(text, reply_markup=keyboard, parse_mode="HTML")
    await query.answer()

@router.callback_query(F.data == "use_hint")
async def use_hint(query: types.CallbackQuery):
    """Hint ishlatish handler"""
    user_id = query.from_user.id
    
    if user_id not in user_games:
        await query.answer("❌ O'yin topilmadi.", show_alert=True)
        return
    
    game = user_games[user_id]
    question = game["question"]
    
    hint_text = await get_question_hint(question)
    
    await query.answer(f"💡 Hint: {hint_text}", show_alert=True)
