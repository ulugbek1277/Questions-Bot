from datetime import datetime

def format_leaderboard(leaderboard_data) -> str:
    """Leaderboard'ni shakllantirib qaytaradi"""
    text = "<b>🏆 Leaderboard (Top 10)</b>\n\n"
    
    for idx, (user_id, username, points) in enumerate(leaderboard_data, 1):
        medal = "🥇" if idx == 1 else "🥈" if idx == 2 else "🥉" if idx == 3 else f"{idx}."
        username_display = username or f"User {user_id}"
        text += f"{medal} <b>{username_display}</b> - {points} балл\n"
    
    return text

def format_user_stats(stats) -> str:
    """Foydalanuvchi statistikasini formatlaydi"""
    if not stats:
        return "Statistika topilmadi"
    
    points, correct, total = stats[0], stats[1], stats[2]
    
    accuracy = (correct / total * 100) if total > 0 else 0
    
    text = f"""<b>📊 Sizning Statistika</b>

💰 Ballaringiz: <b>{points}</b>
✅ To'g'ri javoblar: <b>{correct}/{total}</b>
📈 Aniqlik: <b>{accuracy:.1f}%</b>
"""
    return text

def get_difficulty_emoji(difficulty: int) -> str:
    """Qiyinchilik darajasi uchun emoji"""
    if difficulty == 1:
        return "🟢 Oson"
    elif difficulty == 2:
        return "🟡 O'rta"
    else:
        return "🔴 Qiyin"

def get_category_emoji(category: str) -> str:
    """Kategoriya uchun emoji"""
    categories = {
        "math": "🔢",
        "logic": "🧠",
        "wordgame": "📝"
    }
    return categories.get(category, "❓")
