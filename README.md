# Logic Game Bot - Telegram O'yin Boti

Telegram uchun zamonaviy, to'liq va ishlaydigan mantiqiy o'yin boti.

## Xususiyatlari

✅ **Inline tugmalar** bilan masalalarni tanlash va javob yuborish
✅ **Multi-level o'yin** - oson, o'rta, qiyin masalalar
✅ **Kunlik masala** - har kuni yangi maxsus masala
✅ **Hint tugmasi** - savolga yordam
✅ **Leaderboard** - eng yuqori ballni to'plagan foydalanuvchilar
✅ **Statistika** - shaxsiy o'yin natijalaringiz
✅ **SQLite database** - barcha ma'lumotlar saqlanadi
✅ **Har bir masala bir martalik** - takrorlanmaydi

## O'yin Kategoriyalari

- 🔢 **Matematika** - Raqamli jumboqlar
- 🧠 **Mantiq** - Mantiqiy masalalar
- 📝 **So'z o'yini** - So'z bilan o'yinlar

## O'yin Qoidalari

- To'g'ri javob: +10 балл
- Kunlik masalani to'g'ri yechish: +15 балл
- Hint qo'llash: -2 балл

## O'rnatish va Ishga Tushirish

### 1. Python o'rnatish
Python 3.9+ o'rnatilganligini tekshiring

### 2. Loyiha fayllarini yuklab olish
\`\`\`bash
git clone <repo>
cd logic_game_bot
\`\`\`

### 3. Virtual muhit yaratish
\`\`\`bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
\`\`\`

### 4. Kutubxonalarni o'rnatish
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 5. .env faylini sozlash
\`\`\`bash
BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
ADMIN_ID=YOUR_ADMIN_ID
\`\`\`

### 6. Botni ishga tushirish
\`\`\`bash
python bot.py
\`\`\`

## Telegram Bot Token Olish

1. @BotFather ga xabar yuboring
2. `/newbot` komandasi bilan yangi bot yaratish
3. Bot uchun nomni va username ni kiriting
4. Olingan token'ni `.env` faylida qo'ying

## Fayl Strukturasi

\`\`\`
logic_game_bot/
├── bot.py              # Asosiy fayl
├── config.py           # Konfiguratsiya
├── requirements.txt    # Kutubxonalar
├── .env               # Muhit o'zgaruvchilari
├── data/              # Ma'lumotlar
│   └── user_data.db   # SQLite database
├── handlers/          # Handlerlar
│   ├── start.py       # Menyu va start
│   ├── game.py        # O'yin logikasi
│   ├── daily.py       # Kunlik masala
│   └── leaderboard.py # Leaderboard
└── utils/             # Yordamchi modullar
    ├── db.py          # Database operatsiyalari
    ├── questions.py   # Masalalar
    └── helpers.py     # Yordamchi funksiyalar
\`\`\`

## Masalalarni Qo'shish

`utils/questions.py` faylida `QUESTION_BANK` arrayiga yangi masala qo'shing:

\`\`\`python
{
    "id": "q11",
    "question": "Savolning matni",
    "options": ["A javob", "B javob", "C javob", "D javob"],
    "correct": 0,  # To'g'ri javob indeksi
    "category": "math",  # math, logic, wordgame
    "difficulty": 1,  # 1-oson, 2-o'rta, 3-qiyin
    "hint": "Yordam matni"
}
\`\`\`

## Muammo Hal Qilish

**Bot ishga tusmayapti?**
- BOT_TOKEN to'g'ri kiritilganini tekshiring
- Internet ulanishini tekshiring

**Database xatosi?**
- `data/` papkasini yaratigan ko'ring
- .env faylini to'g'ri konfiguratsiya qiling

**Masalalar ko'rsatilmayapti?**
- `utils/questions.py` faylini tekshiring
- QUESTION_BANK bo'sh emasligini tekshiring

## Litsenziya

MIT

---

**Muallif:** Logic Game Bot Development
**Versiya:** 1.0.0
**Yangilangan:** 2024