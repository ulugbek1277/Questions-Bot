import aiosqlite
import json
from datetime import datetime, timedelta
from config import DB_PATH

async def init_db():
    """Database jadvallari yaratadi"""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                full_name TEXT,
                points INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                daily_completed BOOLEAN DEFAULT 0,
                daily_completed_date DATE
            )
        ''')
        
        await db.execute('''
            CREATE TABLE IF NOT EXISTS user_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                question_id TEXT,
                is_correct BOOLEAN,
                points_earned INTEGER,
                answered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(user_id) REFERENCES users(user_id)
            )
        ''')
        
        await db.execute('''
            CREATE TABLE IF NOT EXISTS daily_challenges (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                question_id TEXT,
                is_completed BOOLEAN DEFAULT 0,
                date DATE DEFAULT CURRENT_DATE,
                FOREIGN KEY(user_id) REFERENCES users(user_id)
            )
        ''')
        
        await db.commit()

async def get_or_create_user(user_id: int, username: str, full_name: str):
    """Foydalanuvchini yaratadi yoki mavjud bo'lsani qaytaradi"""
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            'SELECT * FROM users WHERE user_id = ?',
            (user_id,)
        )
        user = await cursor.fetchone()
        
        if not user:
            await db.execute(
                'INSERT INTO users (user_id, username, full_name) VALUES (?, ?, ?)',
                (user_id, username, full_name)
            )
            await db.commit()
        
        cursor = await db.execute(
            'SELECT * FROM users WHERE user_id = ?',
            (user_id,)
        )
        return await cursor.fetchone()

async def add_points(user_id: int, points: int):
    """Foydalanuvchiga ballar qo'shadi"""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            'UPDATE users SET points = points + ? WHERE user_id = ?',
            (points, user_id)
        )
        await db.commit()

async def record_answer(user_id: int, question_id: str, is_correct: bool, points: int):
    """Javobni recordga olib keyin saqlaydi"""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            '''INSERT INTO user_history 
               (user_id, question_id, is_correct, points_earned) 
               VALUES (?, ?, ?, ?)''',
            (user_id, question_id, is_correct, points)
        )
        await db.commit()

async def get_leaderboard(limit: int = 10):
    """Leaderboard'da eng yuqori ball to'plagan foydalanuvchilar"""
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            '''SELECT user_id, username, points FROM users 
               ORDER BY points DESC LIMIT ?''',
            (limit,)
        )
        return await cursor.fetchall()

async def get_user_stats(user_id: int):
    """Foydalanuvchi statistikasini oladi"""
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            '''SELECT points, 
                      (SELECT COUNT(*) FROM user_history WHERE user_id = ? AND is_correct = 1),
                      (SELECT COUNT(*) FROM user_history WHERE user_id = ?)
               FROM users WHERE user_id = ?''',
            (user_id, user_id, user_id)
        )
        return await cursor.fetchone()

async def check_daily_completed(user_id: int) -> bool:
    """Bugungi kunlik masalani tugatganmi tekshiradi"""
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            '''SELECT id FROM daily_challenges 
               WHERE user_id = ? AND date = CURRENT_DATE AND is_completed = 1''',
            (user_id,)
        )
        result = await cursor.fetchone()
        return result is not None

async def mark_daily_completed(user_id: int, question_id: str):
    """Kunlik masalani tugatilgan deb belgilaydi"""
    async with aiosqlite.connect(DB_PATH) as db:
        # Avvalgi recordni yangilash yoki yangi qo'shish
        await db.execute(
            '''INSERT OR REPLACE INTO daily_challenges 
               (user_id, question_id, is_completed, date) 
               VALUES (?, ?, 1, CURRENT_DATE)''',
            (user_id, question_id)
        )
        await db.commit()

async def get_user_asked_questions(user_id: int) -> set:
    """Foydalanuvchiga oldin berilgan masalalarning ID'larini qaytaradi"""
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            'SELECT DISTINCT question_id FROM user_history WHERE user_id = ?',
            (user_id,)
        )
        rows = await cursor.fetchall()
        return {row[0] for row in rows}
