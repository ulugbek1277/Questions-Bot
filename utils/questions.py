import aiohttp
import random
import json
from typing import Optional, Dict, List

QUESTION_BANK = [
    {
        "id": "q1",
        "question": "Agar sizda 2 ta olma bor va siz yana 3 ta olma sotib olsangiz, jami nechta olma bo'ladi?",
        "options": ["4", "5", "6", "7"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "2 + 3 = ?"
    },
    {
        "id": "q2",
        "question": "Qaysi son 5 ga bo'linadi va 3 ga ham bo'linadi?",
        "options": ["10", "15", "20", "25"],
        "correct": 1,
        "category": "math",
        "difficulty": 2,
        "hint": "30 ga bo'linadigan sonni toping"
    },
    {
        "id": "q3",
        "question": "Agar kelasi hafta dushanba bo'lsa, bugun qaysi kun?",
        "options": ["Dushanba", "Yakshanba", "Shanba", "Chorshanba"],
        "correct": 1,
        "category": "logic",
        "difficulty": 1,
        "hint": "Dushanbadir"
    },
    {
        "id": "q4",
        "question": "Qaysi harfga '0' soni 40 marta takrorlanadi?",
        "options": ["O", "Nol", "Sifr", "D"],
        "correct": 0,
        "category": "wordgame",
        "difficulty": 2,
        "hint": "Ingliz harfini orin qoying"
    },
    {
        "id": "q5",
        "question": "3, 6, 12, 24, ... ketma-ketlikda qaysi son kelib turadi?",
        "options": ["36", "48", "42", "30"],
        "correct": 1,
        "category": "math",
        "difficulty": 3,
        "hint": "Har bir sonni 2 ga ko'paytiring"
    },
    {
        "id": "q6",
        "question": "Qaysi rang quyosh rangiga eng yaqin?",
        "options": ["Ko'k", "Sariq", "Qora", "Oq"],
        "correct": 1,
        "category": "logic",
        "difficulty": 1,
        "hint": "Issiq rangni toping"
    },
    {
        "id": "q7",
        "question": "Agar A = 1, B = 2, ..., Z = 26 bo'lsa, PYTHON harflarining yig'indisi qancha?",
        "options": ["69", "76", "82", "91"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 3,
        "hint": "P(16) + Y(25) + T(20) + H(8) + O(15) + N(14)"
    },
    {
        "id": "q8",
        "question": "Qaysi yanvar oyining raqami?",
        "options": ["11", "1", "10", "2"],
        "correct": 1,
        "category": "logic",
        "difficulty": 1,
        "hint": "Birinchi oy"
    },
    {
        "id": "q9",
        "question": "2^10 qancha teng?",
        "options": ["512", "1024", "256", "2048"],
        "correct": 1,
        "category": "math",
        "difficulty": 3,
        "hint": "2 ni 10 marta o'ziga ko'paytiring"
    },
    {
        "id": "q10",
        "question": "Qaysi shart to'g'ri: 10 > 9 va 5 < 3?",
        "options": ["To'g'ri", "Noto'g'ri", "Noma'lum", "Aralash"],
        "correct": 1,
        "category": "logic",
        "difficulty": 2,
        "hint": "Birinchi to'g'ri, ikkinchisi noto'g'ri"
    },
    {
        "id": "q11",
        "question": "5 + 7 * 2 = ?",
        "options": ["19", "24", "26", "17"],
        "correct": 0,
        "category": "math",
        "difficulty": 2,
        "hint": "Avval ko‘paytirish"
    },
    {
        "id": "q12",
        "question": "Agar soat 3:00 bo‘lsa, 5 soatdan keyin soat nechchi bo‘ladi?",
        "options": ["7:00", "8:00", "6:00", "9:00"],
        "correct": 1,
        "category": "logic",
        "difficulty": 1,
        "hint": "3 + 5"
    },
    {
        "id": "q13",
        "question": "Quyidagilardan qaysi biri undosh harf?",
        "options": ["A", "O", "B", "E"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "Unli emas"
    },
    {
        "id": "q14",
        "question": "Yerning sun’iy yo‘ldoshi nima?",
        "options": ["Oy", "Quyosh", "Mars", "Yulduz"],
        "correct": 0,
        "category": "general",
        "difficulty": 1,
        "hint": "Tungi osmonda ko‘rinadi"
    },
    {
        "id": "q15",
        "question": "12 ning 1/3 qismi nechiga teng?",
        "options": ["3", "4", "6", "2"],
        "correct": 1,
        "category": "math",
        "difficulty": 2,
        "hint": "12 ÷ 3"
    },
    {
        "id": "q16",
        "question": "'BOOK' so‘zida nechta harf bor?",
        "options": ["3", "4", "5", "6"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "B-O-O-K"
    },
    {
        "id": "q17",
        "question": "Qaysi oyda 28 kun bo‘ladi?",
        "options": ["Faqat fevral", "Hamma oyda", "Mart", "Aprel"],
        "correct": 1,
        "category": "logic",
        "difficulty": 2,
        "hint": "Har oy >28 kun"
    },
    {
        "id": "q18",
        "question": "9 * 9 = ?",
        "options": ["72", "81", "99", "89"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "9ning kvadrati"
    },
    {
        "id": "q19",
        "question": "Eng katta qit’a qaysi?",
        "options": ["Yevropa", "Osiyo", "Afrika", "Amerika"],
        "correct": 1,
        "category": "general",
        "difficulty": 2,
        "hint": "Xitoy, Hindiston shu yerda"
    },
    {
        "id": "q20",
        "question": "Agar bugun seshanba bo‘lsa, kecha qaysi kun edi?",
        "options": ["Dushanba", "Yakshanba", "Chorshanba", "Juma"],
        "correct": 0,
        "category": "logic",
        "difficulty": 1,
        "hint": "Bir kun orqaga"
    },
    {
        "id": "q21",
        "question": "27 ni 3 ga bo‘lsak nechchi bo‘ladi?",
        "options": ["8", "7", "9", "6"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "27 ÷ 3"
    },
    {
        "id": "q22",
        "question": "Qaysi so‘zda 'a' harfi yo‘q?",
        "options": ["Sana", "Bata", "Uch", "Atlas"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 2,
        "hint": "'Uch' harflari"
    },
    {
        "id": "q23",
        "question": "Odamda nechta barmoq bor (qo‘l va oyoq)?",
        "options": ["15", "20", "18", "22"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "5+5 qo‘l, 5+5 oyoq"
    },
    {
        "id": "q24",
        "question": "5, 10, 20, ... keyingi son?",
        "options": ["25", "30", "40", "50"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "Har safar ×2"
    },
    {
        "id": "q25",
        "question": "Minimal musbat juft son?",
        "options": ["0", "1", "2", "4"],
        "correct": 2,
        "category": "logic",
        "difficulty": 1,
        "hint": "Juft va musbat"
    },
    {
        "id": "q26",
        "question": "Telefon raqami nechta raqamdan iborat (O‘zbekistonda)?",
        "options": ["7", "9", "12", "13"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "XX XXX XX XX"
    },
    {
        "id": "q27",
        "question": "2 + 2 * 2 = ?",
        "options": ["6", "8", "4", "2"],
        "correct": 0,
        "category": "math",
        "difficulty": 1,
        "hint": "Ko‘paytirish avval"
    },
    {
        "id": "q28",
        "question": "Qaysi hayvon uchmaydi?",
        "options": ["Baliq", "Quyon", "Qush", "Kapalak"],
        "correct": 1,
        "category": "logic",
        "difficulty": 1,
        "hint": "Yerda yuradi"
    },
    {
        "id": "q29",
        "question": "Ingliz tilida 'cat' so‘zi nimani anglatadi?",
        "options": ["It", "Mushuk", "Qush", "Sigir"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "Miyovlaydi"
    },
    {
        "id": "q30",
        "question": "ROM to‘liq nomi?",
        "options": ["Read Only Memory", "Random Open Mode", "Run On Machine", "Right Order Module"],
        "correct": 0,
        "category": "general",
        "difficulty": 3,
        "hint": "Faqat o‘qiladi"
    },

    {
        "id": "q31",
        "question": "3^3 = ?",
        "options": ["6", "9", "12", "27"],
        "correct": 3,
        "category": "math",
        "difficulty": 2,
        "hint": "3×3×3"
    },
    {
        "id": "q32",
        "question": "'UZBEKISTAN' so‘zida nechta unli bor?",
        "options": ["3", "4", "5", "6"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 2,
        "hint": "U, E, I, A, A"
    },
    {
        "id": "q33",
        "question": "Dunyoning eng katta okeani?",
        "options": ["Atlantika", "Tinch", "Shimoliy muz", "Hind"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "Tinch okeani eng katta"
    },
    {
        "id": "q34",
        "question": "Agar 100 – x = 40 bo‘lsa, x nechchi?",
        "options": ["40", "50", "60", "70"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "100 - ? = 40"
    },
    {
        "id": "q35",
        "question": "Qaysi birida faqat hayvonlar berilgan?",
        "options": ["It, mushuk, daraxt", "Baliq, quyon, sher", "Qaldirg‘och, stol, sigir", "Bo‘ri, kitob, ot"],
        "correct": 1,
        "category": "logic",
        "difficulty": 2,
        "hint": "Narsalar bo‘lmagan variant"
    },
    {
        "id": "q36",
        "question": "4 km nechcha metr?",
        "options": ["400", "4000", "40 000", "4"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "1 km = 1000 m"
    },
    {
        "id": "q37",
        "question": "Alifboning birinchi undosh harfi?",
        "options": ["A", "B", "D", "G"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 2,
        "hint": "A dan keyingi"
    },
    {
        "id": "q38",
        "question": "Yer shakli qanday?",
        "options": ["Kvadrat", "Sfera", "Uzuk", "Silindr"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "Dumaloq"
    },
    {
        "id": "q39",
        "question": "14 + 28 = ?",
        "options": ["32", "42", "38", "44"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "14 + 20 = 34, +8 = ?"
    },
    {
        "id": "q40",
        "question": "Qaysi biri issiq rang?",
        "options": ["Ko‘k", "Yashil", "Qizil", "Binafsha"],
        "correct": 2,
        "category": "logic",
        "difficulty": 1,
        "hint": "Olov rangi"
    },

    {
        "id": "q41",
        "question": "2, 4, 8, 16, ... keyingi son?",
        "options": ["20", "24", "32", "18"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "×2"
    },
    {
        "id": "q42",
        "question": "Qaysi so‘z teskari o‘qilganda ham o‘zgarmaydi?",
        "options": ["NON", "KITOB", "TUT", "UY"],
        "correct": 0,
        "category": "wordgame",
        "difficulty": 3,
        "hint": "Palindrom"
    },
    {
        "id": "q43",
        "question": "Yil fasllari nechta?",
        "options": ["2", "3", "4", "5"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "Bahor, yoz..."
    },
    {
        "id": "q44",
        "question": "6 * 7 = ?",
        "options": ["42", "36", "48", "40"],
        "correct": 0,
        "category": "math",
        "difficulty": 1,
        "hint": "6×7"
    },
    {
        "id": "q45",
        "question": "Qaysi biri jonli?",
        "options": ["Tosh", "Daraxt", "Suv", "Havo"],
        "correct": 1,
        "category": "logic",
        "difficulty": 1,
        "hint": "O‘sadi"
    },
    {
        "id": "q46",
        "question": "Dunyoning eng uzun daryosi?",
        "options": ["Amazonka", "Nil", "Yenisey", "Amudaryo"],
        "correct": 1,
        "category": "general",
        "difficulty": 2,
        "hint": "Afrikada"
    },
    {
        "id": "q47",
        "question": "10 ning 20% nechiga teng?",
        "options": ["1", "2", "3", "4"],
        "correct": 1,
        "category": "math",
        "difficulty": 2,
        "hint": "10×0.2"
    },
    {
        "id": "q48",
        "question": "'Apple' so‘zining ma’nosi?",
        "options": ["Banana", "Olma", "Nok", "Anor"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "Meva"
    },
    {
        "id": "q49",
        "question": "Eng kichik tub son?",
        "options": ["1", "2", "3", "5"],
        "correct": 1,
        "category": "math",
        "difficulty": 2,
        "hint": "Yagona juft tub son"
    },
    {
        "id": "q50",
        "question": "O‘zbek tilida nechta unli bor?",
        "options": ["5", "6", "9", "7"],
        "correct": 2,
        "category": "general",
        "difficulty": 3,
        "hint": "A, O, U, E ... "
    },

    {
        "id": "q51",
        "question": "7 + 8 − 5 = ?",
        "options": ["8", "10", "12", "15"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "Avval qo‘shing"
    },
    {
        "id": "q52",
        "question": "Qaysi biri juft son?",
        "options": ["11", "13", "18", "21"],
        "correct": 2,
        "category": "logic",
        "difficulty": 1,
        "hint": "2 ga bo‘linadi"
    },
    {
        "id": "q53",
        "question": "Kompyuterning miyasi deb nimaga aytiladi?",
        "options": ["SSD", "RAM", "CPU", "Mouse"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "Processor"
    },
    {
        "id": "q54",
        "question": "'PROGRAM' so‘zida nechta harf bor?",
        "options": ["6", "7", "8", "9"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "P-R-O-G-R-A-M"
    },
    {
        "id": "q55",
        "question": "Kvadratning nechta tomoni bor?",
        "options": ["3", "4", "5", "6"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "To‘rtburchak"
    },
    {
        "id": "q56",
        "question": "Qaysi hayvon sut bilan oziqlanadi?",
        "options": ["Baliq", "Quyon", "Ilon", "Qush"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "Sut emizuvchilar"
    },
    {
        "id": "q57",
        "question": "100 ÷ 4 = ?",
        "options": ["20", "25", "30", "15"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "Yuzni to‘rtga bo‘ling"
    },
    {
        "id": "q58",
        "question": "Qaysi biri rang emas?",
        "options": ["Ko‘k", "Qora", "Uch", "Sariq"],
        "correct": 2,
        "category": "logic",
        "difficulty": 1,
        "hint": "Son"
    },
    {
        "id": "q59",
        "question": "Qaysi biri to‘g‘ri yozilgan?",
        "options": ["Kitop", "Kitob", "Kitab", "Kotib"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "To‘g‘ri imlo"
    },
    {
        "id": "q60",
        "question": "1 kg nechta gramm?",
        "options": ["10", "100", "500", "1000"],
        "correct": 3,
        "category": "general",
        "difficulty": 1,
        "hint": "1 kg = ? g"
    },
    {
        "id": "q61",
        "question": "25 ning kvadrati nechaga teng?",
        "options": ["525", "625", "725", "525"],
        "correct": 1,
        "category": "math",
        "difficulty": 3,
        "hint": "25 × 25"
    },
    {
        "id": "q62",
        "question": "Qaysi oyda 31 kun bor?",
        "options": ["Aprel", "Iyun", "Iyul", "Noyabr"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "Yoz oylaridan biri"
    },
    {
        "id": "q63",
        "question": "3 ta juft sonni toping",
        "options": ["2, 4, 6", "1, 3, 5", "3, 6, 9", "7, 11, 13"],
        "correct": 0,
        "category": "logic",
        "difficulty": 1,
        "hint": "Hammasi 2 ga bo‘linadi"
    },
    {
        "id": "q64",
        "question": "'Computer' so‘zida nechta harf bor?",
        "options": ["6", "7", "8", "9"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "C-O-M-P-U-T-E-R"
    },
    {
        "id": "q65",
        "question": "18 ÷ 3 = ?",
        "options": ["3", "5", "6", "9"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "18 ni 3 ga bo‘ling"
    },
    {
        "id": "q66",
        "question": "Quyoshga eng yaqin sayyora qaysi?",
        "options": ["Venera", "Yupiter", "Merkuriy", "Mars"],
        "correct": 2,
        "category": "general",
        "difficulty": 2,
        "hint": "Eng kichik sayyora"
    },
    {
        "id": "q67",
        "question": "Qaysi biri to‘g‘ri taqqoslash?",
        "options": ["7 > 10", "3 < 1", "9 > 4", "6 < 2"],
        "correct": 2,
        "category": "logic",
        "difficulty": 1,
        "hint": "9 katta 4 dan"
    },
    {
        "id": "q68",
        "question": "1 soat nechta daqiqa?",
        "options": ["30", "60", "90", "120"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "1 soat = ? daqiqa"
    },
    {
        "id": "q69",
        "question": "7 × 8 = ?",
        "options": ["56", "48", "63", "54"],
        "correct": 0,
        "category": "math",
        "difficulty": 2,
        "hint": "Yodlash jadvali"
    },
    {
        "id": "q70",
        "question": "Qaysi so‘zda faqat unli harflar bor?",
        "options": ["AEO", "ALA", "UTA", "ONO"],
        "correct": 0,
        "category": "wordgame",
        "difficulty": 3,
        "hint": "Undosh ishlatilmagan"
    },

    {
        "id": "q71",
        "question": "Daraxtlar nimani chiqaradi?",
        "options": ["Kislorod", "Azot", "Uglerod", "Gidrogen"],
        "correct": 0,
        "category": "general",
        "difficulty": 1,
        "hint": "Oxygen"
    },
    {
        "id": "q72",
        "question": "4! (faktorial) nechiga teng?",
        "options": ["12", "24", "16", "20"],
        "correct": 1,
        "category": "math",
        "difficulty": 3,
        "hint": "4×3×2×1"
    },
    {
        "id": "q73",
        "question": "«Oq va qora» iborasida nechta rang bor?",
        "options": ["1", "2", "3", "4"],
        "correct": 1,
        "category": "logic",
        "difficulty": 1,
        "hint": "Oq + Qora"
    },
    {
        "id": "q74",
        "question": "'PYTHON' so‘zidagi 3-harf qaysi?",
        "options": ["T", "Y", "P", "H"],
        "correct": 0,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "P-Y-T"
    },
    {
        "id": "q75",
        "question": "5 ning kubi 5³ nechiga teng?",
        "options": ["25", "75", "125", "150"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "5 × 5 × 5"
    },
    {
        "id": "q76",
        "question": "Odamda nechta yurak bor?",
        "options": ["1", "2", "3", "4"],
        "correct": 0,
        "category": "general",
        "difficulty": 1,
        "hint": "Faqat bitta"
    },
    {
        "id": "q77",
        "question": "Nechta tomonli geometrik shakl 'uchburchak'?",
        "options": ["2", "3", "4", "5"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "Nomida ham bor"
    },
    {
        "id": "q78",
        "question": "Qaysi biri mantiqan mos kelmaydi?",
        "options": ["Olma", "Anor", "Baliq", "Nok"],
        "correct": 2,
        "category": "logic",
        "difficulty": 2,
        "hint": "Bu meva emas"
    },
    {
        "id": "q79",
        "question": "O‘zbekiston poytaxti?",
        "options": ["Buxoro", "Samarqand", "Toshkent", "Namangan"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "Eng katta shahar"
    },
    {
        "id": "q80",
        "question": "10 + (5 × 2) = ?",
        "options": ["15", "20", "25", "30"],
        "correct": 1,
        "category": "math",
        "difficulty": 2,
        "hint": "Avval ko‘paytirish"
    },

    {
        "id": "q81",
        "question": "Qaysi so‘zda eng ko‘p undosh bor?",
        "options": ["QIRG‘IZ", "KITOB", "MAKTAB", "SAVOL"],
        "correct": 0,
        "category": "wordgame",
        "difficulty": 3,
        "hint": "Q,R,G‘,Z"
    },
    {
        "id": "q82",
        "question": "Osmondan yog‘adigan suv tomchilari nima deyiladi?",
        "options": ["Bug‘", "Qor", "Yomg‘ir", "Tuman"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "Namlik + bulut"
    },
    {
        "id": "q83",
        "question": "6² = ?",
        "options": ["32", "34", "36", "42"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "6×6"
    },
    {
        "id": "q84",
        "question": "Qaysi biri mantiqan mos emas?",
        "options": ["Daraxt", "Gul", "Chorrah", "O‘t"],
        "correct": 2,
        "category": "logic",
        "difficulty": 2,
        "hint": "Bu o‘simlik emas"
    },
    {
        "id": "q85",
        "question": "Yilning eng qisqa oyi qaysi?",
        "options": ["Yanvar", "Fevral", "Mart", "May"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "28/29 kun"
    },
    {
        "id": "q86",
        "question": "1000 ÷ 100 = ?",
        "options": ["1", "5", "10", "100"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "Uchta nolni uchir"
    },
    {
        "id": "q87",
        "question": "Qaysi biri jonivor emas?",
        "options": ["Fil", "Sher", "Bo‘ri", "Bulut"],
        "correct": 3,
        "category": "logic",
        "difficulty": 1,
        "hint": "Havo massasi"
    },
    {
        "id": "q88",
        "question": "'BOOK' so‘zining ma’nosi nima?",
        "options": ["Daftar", "Kitob", "Qalam", "Doskа"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "O‘qish uchun"
    },
    {
        "id": "q89",
        "question": "8 + 12 = ?",
        "options": ["18", "20", "22", "16"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "8 ga 12 qo‘shing"
    },
    {
        "id": "q90",
        "question": "Qaysi so‘z 'katta' ma’nosini bildiradi?",
        "options": ["Ulkan", "Yoqimli", "Sokin", "Yangi"],
        "correct": 0,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "Sinonim"
    },

    {
        "id": "q91",
        "question": "Qaysi hayvon eng tez yuguradi?",
        "options": ["Sher", "Chita", "Ot", "Bo‘ri"],
        "correct": 1,
        "category": "general",
        "difficulty": 2,
        "hint": "Dunyodagi eng tezkor"
    },
    {
        "id": "q92",
        "question": "81 ning kvadrat ildizi?",
        "options": ["8", "9", "7", "6"],
        "correct": 1,
        "category": "math",
        "difficulty": 2,
        "hint": "9 × 9 = 81"
    },
    {
        "id": "q93",
        "question": "Qaysi biri mantiqan mos kelmaydi?",
        "options": ["Qalam", "Ruchka", "Kitob", "Stol"],
        "correct": 3,
        "category": "logic",
        "difficulty": 2,
        "hint": "Yozish uchun emas"
    },
    {
        "id": "q94",
        "question": "'SMART' so‘zida nechta undosh bor?",
        "options": ["3", "4", "5", "2"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 2,
        "hint": "S, M, R, T"
    },
    {
        "id": "q95",
        "question": "12 × 6 = ?",
        "options": ["60", "70", "72", "78"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "12×6"
    },
    {
        "id": "q96",
        "question": "Yerning markazida nima bor?",
        "options": ["Muz", "Olov", "Metall yadro", "Suv"],
        "correct": 2,
        "category": "general",
        "difficulty": 3,
        "hint": "Temir-nikel"
    },
    {
        "id": "q97",
        "question": "10 va 20 orasidagi yagona tub son?",
        "options": ["11", "13", "17", "Barchasi"],
        "correct": 3,
        "category": "math",
        "difficulty": 3,
        "hint": "10-20 oralig‘ida 11,13,17 bor"
    },
    {
        "id": "q98",
        "question": "Qaysi biri jism emas?",
        "options": ["To‘p", "Kitob", "Shamol", "Stol"],
        "correct": 2,
        "category": "logic",
        "difficulty": 2,
        "hint": "Ko‘rinmaydi"
    },
    {
        "id": "q99",
        "question": "'HELLO' so‘zida nechta L bor?",
        "options": ["1", "2", "3", "4"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "H-E-L-L-O"
    },
    {
        "id": "q100",
        "question": "6 + 6 + 6 = ?",
        "options": ["16", "18", "20", "22"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "6×3"
    },

    {
        "id": "q101",
        "question": "Qaysi hayvon sut ichmaydi?",
        "options": ["Sigir", "Baliq", "Mushuk", "Ot"],
        "correct": 1,
        "category": "general",
        "difficulty": 2,
        "hint": "Suv jonzoti"
    },
    {
        "id": "q102",
        "question": "4² + 2² = ?",
        "options": ["18", "20", "16", "10"],
        "correct": 0,
        "category": "math",
        "difficulty": 2,
        "hint": "16 + 4"
    },
    {
        "id": "q103",
        "question": "Qaysi biri mantiqan mos kelmaydi?",
        "options": ["Yoz", "Bahor", "Fasl", "Qish"],
        "correct": 2,
        "category": "logic",
        "difficulty": 2,
        "hint": "Uch oylik emas"
    },
    {
        "id": "q104",
        "question": "'BANANA' so‘zida nechta 'A' bor?",
        "options": ["2", "3", "4", "5"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "B-A-N-A-N-A"
    },
    {
        "id": "q105",
        "question": "50% bu nechaga teng?",
        "options": ["1/2", "1/4", "2/4", "3/4"],
        "correct": 0,
        "category": "math",
        "difficulty": 2,
        "hint": "50% = 0.5 = ?"
    },
    {
        "id": "q106",
        "question": "Dunyoning eng baland tog‘i?",
        "options": ["Everest", "K2", "Pamir", "Alpomish"],
        "correct": 0,
        "category": "general",
        "difficulty": 1,
        "hint": "8848 m"
    },
    {
        "id": "q107",
        "question": "9 × 11 = ?",
        "options": ["90", "99", "89", "109"],
        "correct": 1,
        "category": "math",
        "difficulty": 2,
        "hint": "9×10 + 9"
    },
    {
        "id": "q108",
        "question": "Qaysi biri so‘z emas?",
        "options": ["Uy", "Kitob", "123", "Daraxt"],
        "correct": 2,
        "category": "logic",
        "difficulty": 2,
        "hint": "Bu son"
    },
    {
        "id": "q109",
        "question": "'WORLD' so‘zidagi o‘rta harf qaysi?",
        "options": ["R", "O", "L", "W"],
        "correct": 0,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "W-O-R-L-D"
    },
    {
        "id": "q110",
        "question": "2 litr nechta millilitr?",
        "options": ["200", "2000", "20 000", "2"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "1 L = 1000 ml"
    },
    {
        "id": "q111",
        "question": "7 ning kvadrati nechiga teng?",
        "options": ["42", "47", "49", "57"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "7 × 7"
    },
    {
        "id": "q112",
        "question": "Qaysi davlat poytaxti Tokiodir?",
        "options": ["Xitoy", "Koreya", "Yaponiya", "Tayvan"],
        "correct": 2,
        "category": "general",
        "difficulty": 2,
        "hint": "Samuraylar yurti"
    },
    {
        "id": "q113",
        "question": "56 ÷ 7 = ?",
        "options": ["6", "7", "8", "9"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "56 ni 7 ga bo‘ling"
    },
    {
        "id": "q114",
        "question": "Qaysi so‘zda 'q' harfi bor?",
        "options": ["Olma", "Qalam", "Uy", "Gul"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "Yozish uchun ishlatiladi"
    },
    {
        "id": "q115",
        "question": "Metallarning qaysi biri oltin rangda?",
        "options": ["Oltin", "Temir", "Mis", "Kumush"],
        "correct": 0,
        "category": "general",
        "difficulty": 1,
        "hint": "Eng qimmatbaho"
    },
    {
        "id": "q116",
        "question": "3, 9, 27, ... keyingi son?",
        "options": ["54", "72", "81", "99"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "Har safar ×3"
    },
    {
        "id": "q117",
        "question": "Qaysi biri tirik jonzot?",
        "options": ["Tosh", "Kitob", "Quyon", "Mashina"],
        "correct": 2,
        "category": "logic",
        "difficulty": 1,
        "hint": "Sakraydi"
    },
    {
        "id": "q118",
        "question": "Dunyoning eng ko‘p aholiga ega davlati?",
        "options": ["AQSH", "Xitoy", "Rossiya", "Hindiston"],
        "correct": 3,
        "category": "general",
        "difficulty": 2,
        "hint": "1.4 milliard"
    },
    {
        "id": "q119",
        "question": "120 ÷ 6 = ?",
        "options": ["10", "15", "18", "20"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "120 / 6"
    },
    {
        "id": "q120",
        "question": "Qaysi so‘z 'tez' so‘zining sinonimi?",
        "options": ["Sekin", "Barqaror", "Yilday", "Jim"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "Juda tez"
    },

    {
        "id": "q121",
        "question": "1 metr nechta santimetr?",
        "options": ["10", "50", "100", "1000"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "m → cm"
    },
    {
        "id": "q122",
        "question": "25 + 17 = ?",
        "options": ["36", "39", "42", "44"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "25 + (20 - 3)"
    },
    {
        "id": "q123",
        "question": "'TELEGRAM' so‘zida nechta harf bor?",
        "options": ["6", "8", "9", "10"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "T-E-L-E-G-R-A-M"
    },
    {
        "id": "q124",
        "question": "Qaysi biri sut emizuvchi hayvon?",
        "options": ["Qarg‘a", "Baliq", "Fil", "Kapalak"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "Eng katta quruqlik hayvoni"
    },
    {
        "id": "q125",
        "question": "Squared: 11² nechiga teng?",
        "options": ["111", "121", "132", "144"],
        "correct": 1,
        "category": "math",
        "difficulty": 2,
        "hint": "11 × 11"
    },
    {
        "id": "q126",
        "question": "Qaysi biri to‘g‘ri: 3 < 4 < 5?",
        "options": ["Ha", "Yo‘q", "Noma’lum", "Ikkalasi ham"],
        "correct": 0,
        "category": "logic",
        "difficulty": 1,
        "hint": "3 kichik"
    },
    {
        "id": "q127",
        "question": "Qaysi davlat poytaxti Parij?",
        "options": ["Ispaniya", "Italiya", "Fransiya", "Belgiya"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "Eiffel minorasi"
    },
    {
        "id": "q128",
        "question": "81 ÷ 9 = ?",
        "options": ["8", "9", "7", "6"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "9 × ? = 81"
    },
    {
        "id": "q129",
        "question": "'SON' so‘zida nechta unli harf bor?",
        "options": ["0", "1", "2", "3"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "'O'"
    },
    {
        "id": "q130",
        "question": "Eng katta materik qaysi?",
        "options": ["Afrika", "Osiyo", "Amerika", "Evropa"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "Eng aholi ko‘p materik"
    },

    {
        "id": "q131",
        "question": "10 × 15 = ?",
        "options": ["100", "110", "120", "150"],
        "correct": 3,
        "category": "math",
        "difficulty": 1,
        "hint": "10 × ..."
    },
    {
        "id": "q132",
        "question": "Qaysi biri palindrom emas?",
        "options": ["NON", "TUT", "KEK", "KITOB"],
        "correct": 3,
        "category": "wordgame",
        "difficulty": 3,
        "hint": "Oldi-orqasi bir xil emas"
    },
    {
        "id": "q133",
        "question": "Inson miyasida nechta yarim shar bor?",
        "options": ["1", "2", "3", "4"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "Chap va o‘ng"
    },
    {
        "id": "q134",
        "question": "144 ning kvadrat ildizi?",
        "options": ["10", "11", "12", "13"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "12 × 12"
    },
    {
        "id": "q135",
        "question": "Qaysi biri mantiqan mos emas?",
        "options": ["Stol", "Stul", "Divan", "Qarg‘a"],
        "correct": 3,
        "category": "logic",
        "difficulty": 1,
        "hint": "Hayvon"
    },
    {
        "id": "q136",
        "question": "Dunyoning eng uzun daryosi?",
        "options": ["Amazonka", "Nil", "Kongo", "Missisipi"],
        "correct": 1,
        "category": "general",
        "difficulty": 2,
        "hint": "Afrikada"
    },
    {
        "id": "q137",
        "question": "17 + 28 = ?",
        "options": ["44", "45", "46", "47"],
        "correct": 1,
        "category": "math",
        "difficulty": 2,
        "hint": "17 + (30 - 2)"
    },
    {
        "id": "q138",
        "question": "Ingliz tilida 'blue' nimani anglatadi?",
        "options": ["Oq", "Qizil", "Ko‘k", "Sariq"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "Rang"
    },
    {
        "id": "q139",
        "question": "Qaysi so‘zda eng ko‘p harf bor?",
        "options": ["Olma", "Banan", "Kompyuter", "Yomg‘ir"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "Uzun so‘z"
    },
    {
        "id": "q140",
        "question": "100 − 47 = ?",
        "options": ["43", "53", "57", "63"],
        "correct": 0,
        "category": "math",
        "difficulty": 1,
        "hint": "100 - 50 + 3"
    },

    {
        "id": "q141",
        "question": "Qaysi hayvon uchadi?",
        "options": ["Mushuk", "Tovuq", "Sigir", "Ilon"],
        "correct": 1,
        "category": "logic",
        "difficulty": 1,
        "hint": "Patlari bor"
    },
    {
        "id": "q142",
        "question": "'O‘ZBEK' so‘zida nechta unli bor?",
        "options": ["1", "2", "3", "4"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 2,
        "hint": "O‘, E"
    },
    {
        "id": "q143",
        "question": "65 ÷ 5 = ?",
        "options": ["11", "12", "13", "14"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "5 × ? = 65"
    },
    {
        "id": "q144",
        "question": "Qaysi davlatda eng ko‘p vulqon bor?",
        "options": ["Yaponiya", "Indoneziya", "Italiya", "Turkiya"],
        "correct": 1,
        "category": "general",
        "difficulty": 3,
        "hint": "10 000 dan ortiq orollar"
    },
    {
        "id": "q145",
        "question": "8! faktorial nechiga teng?",
        "options": ["40320", "5040", "720", "20000"],
        "correct": 0,
        "category": "math",
        "difficulty": 3,
        "hint": "8 × 7 × ..."
    },
    {
        "id": "q146",
        "question": "Qaysi biri mantiqan mos emas?",
        "options": ["Bahor", "Yoz", "Tunda", "Kuz"],
        "correct": 2,
        "category": "logic",
        "difficulty": 2,
        "hint": "Fasl emas"
    },
    {
        "id": "q147",
        "question": "'GREEN' so‘zida nechta undosh bor?",
        "options": ["2", "3", "4", "5"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 2,
        "hint": "G,R,N"
    },
    {
        "id": "q148",
        "question": "180 ÷ 12 = ?",
        "options": ["10", "12", "15", "18"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "12 × ? = 180"
    },
    {
        "id": "q149",
        "question": "Dunyodagi eng baland minora?",
        "options": ["Eiffel", "Burj Xalifa", "Shanxay minorasi", "CN Tower"],
        "correct": 1,
        "category": "general",
        "difficulty": 2,
        "hint": "828 metr"
    },
    {
        "id": "q150",
        "question": "'WATER' so‘zida nechta harf bor?",
        "options": ["4", "5", "6", "7"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "W-A-T-E-R"
    },

    {
        "id": "q151",
        "question": "9 × 14 = ?",
        "options": ["116", "118", "126", "136"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "9 × (10 + 4)"
    },
    {
        "id": "q152",
        "question": "Quyosh tizimida nechta sayyora bor?",
        "options": ["7", "8", "9", "10"],
        "correct": 1,
        "category": "general",
        "difficulty": 2,
        "hint": "Pluton sayyora emas"
    },
    {
        "id": "q153",
        "question": "Qaysi biri rang emas?",
        "options": ["Binafsha", "Jigarrang", "Shamol", "Sariq"],
        "correct": 2,
        "category": "logic",
        "difficulty": 1,
        "hint": "Bu fizik hodisa"
    },
    {
        "id": "q154",
        "question": "33 + 44 = ?",
        "options": ["77", "76", "78", "80"],
        "correct": 0,
        "category": "math",
        "difficulty": 1,
        "hint": "30+40, 3+4"
    },
    {
        "id": "q155",
        "question": "'TOMORQA' so‘zida nechta unli bor?",
        "options": ["3", "4", "5", "6"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 2,
        "hint": "O,O,A,A"
    },
    {
        "id": "q156",
        "question": "Delfin qaysi turga kiradi?",
        "options": ["Baliq", "Quyruq", "Sut emizuvchi", "Has-hashorot"],
        "correct": 2,
        "category": "general",
        "difficulty": 3,
        "hint": "Sut bilan oziqlantiradi"
    },
    {
        "id": "q157",
        "question": "7 × 17 = ?",
        "options": ["109", "119", "127", "107"],
        "correct": 1,
        "category": "math",
        "difficulty": 3,
        "hint": "7 × (20 - 3)"
    },
    {
        "id": "q158",
        "question": "'CAR' so‘zining tarjimasi?",
        "options": ["Ko‘prik", "Mashina", "Uy", "Yonish"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "Haydash mumkin"
    },
    {
        "id": "q159",
        "question": "Qaysi biri mantiqan mos emas?",
        "options": ["2", "4", "6", "9"],
        "correct": 3,
        "category": "logic",
        "difficulty": 1,
        "hint": "Toq"
    },
    {
        "id": "q160",
        "question": "Square: 15² nechiga teng?",
        "options": ["215", "225", "235", "245"],
        "correct": 1,
        "category": "math",
        "difficulty": 3,
        "hint": "15×15"
    },

    {
        "id": "q161",
        "question": "Dunyodagi eng katta yer hayvoni?",
        "options": ["Fil", "Begemot", "Sher", "Kapalak"],
        "correct": 0,
        "category": "general",
        "difficulty": 1,
        "hint": "Uzoq xotirali"
    },
    {
        "id": "q162",
        "question": "56 + 37 = ?",
        "options": ["89", "92", "93", "94"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "56+(40−3)"
    },
    {
        "id": "q163",
        "question": "Qaysi so‘z 'katta' so‘ziga zid ma’noli?",
        "options": ["Uzoq", "Kichik", "Tez", "Sokin"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "Opposite"
    },
    {
        "id": "q164",
        "question": "Eng katta okean qaysi?",
        "options": ["Atlantika", "Hind", "Tinch", "Shimoliy muz"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "Pacific"
    },
    {
        "id": "q165",
        "question": "14 × 12 = ?",
        "options": ["168", "172", "178", "188"],
        "correct": 0,
        "category": "math",
        "difficulty": 3,
        "hint": "14×(10+2)"
    },
    {
        "id": "q166",
        "question": "Qaysi biri mantiqan mos emas?",
        "options": ["Kitob", "Daftar", "Qalam", "Mushuk"],
        "correct": 3,
        "category": "logic",
        "difficulty": 1,
        "hint": "O‘quv quroli emas"
    },
    {
        "id": "q167",
        "question": "'MONDAY' so‘zi haftaning qaysi kuni?",
        "options": ["Yakshanba", "Dushanba", "Chorshanba", "Payshanba"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "1-kun"
    },
    {
        "id": "q168",
        "question": "Qaysi so‘zda faqat undosh harflar bor?",
        "options": ["STR", "STA", "RIS", "URT"],
        "correct": 0,
        "category": "wordgame",
        "difficulty": 3,
        "hint": "Hech unli yo‘q"
    },
    {
        "id": "q169",
        "question": "27 × 3 = ?",
        "options": ["60", "70", "81", "90"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "27+27+27"
    },
    {
        "id": "q170",
        "question": "Arslon qaysi oilaga mansub?",
        "options": ["Sudraluvchi", "Qushlar", "Mushuksimonlar", "Baliqlar"],
        "correct": 2,
        "category": "general",
        "difficulty": 2,
        "hint": "Kuchli yirtqich"
    },

    {
        "id": "q171",
        "question": "112 − 48 = ?",
        "options": ["52", "60", "64", "70"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "112 − 50 + 2"
    },
    {
        "id": "q172",
        "question": "Qaysi biri mantiqan mos emas?",
        "options": ["Olcha", "Gilos", "Anjir", "Masofa"],
        "correct": 3,
        "category": "logic",
        "difficulty": 2,
        "hint": "Bu meva emas"
    },
    {
        "id": "q173",
        "question": "'DOG' so‘zining ma’nosi?",
        "options": ["Mushuk", "It", "Sigir", "Quyon"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "Bow-wow"
    },
    {
        "id": "q174",
        "question": "75 ÷ 5 = ?",
        "options": ["10", "12", "15", "20"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "5×15=75"
    },
    {
        "id": "q175",
        "question": "'TAKE' so‘zida nechta unli bor?",
        "options": ["1", "2", "3", "4"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "A, E"
    },
    {
        "id": "q176",
        "question": "Eng katta quruqlik yirtqichi?",
        "options": ["Arslon", "Ayig‘", "Yo‘lbars", "Bo‘ri"],
        "correct": 2,
        "category": "general",
        "difficulty": 2,
        "hint": "Sibir yo‘lbarsi juda katta"
    },
    {
        "id": "q177",
        "question": "13 × 9 = ?",
        "options": ["107", "117", "127", "137"],
        "correct": 1,
        "category": "math",
        "difficulty": 2,
        "hint": "9×10 + 9×3"
    },
    {
        "id": "q178",
        "question": "Qaysi so‘z palindrom?",
        "options": ["KO‘K", "SAS", "KITOB", "OLMA"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 3,
        "hint": "Oldi-orqasi bir xil"
    },
    {
        "id": "q179",
        "question": "'London' qaysi davlat poytaxti?",
        "options": ["Fransiya", "Angliya", "Shvetsiya", "Polsha"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "United Kingdom"
    },
    {
        "id": "q180",
        "question": "18 × 8 = ?",
        "options": ["128", "136", "144", "154"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "18×(10−2)"
    },

    {
        "id": "q181",
        "question": "Eng uzun hayvon qaysi?",
        "options": ["Timsoh", "Zirafa", "Ilon (anaconda)", "Ot"],
        "correct": 2,
        "category": "general",
        "difficulty": 3,
        "hint": "Daryolarda yashaydi"
    },
    {
        "id": "q182",
        "question": "42 + 58 = ?",
        "options": ["100", "102", "104", "106"],
        "correct": 0,
        "category": "math",
        "difficulty": 1,
        "hint": "42+58 = 100"
    },
    {
        "id": "q183",
        "question": "'FAST' so‘zining antonimi qaysi?",
        "options": ["Soon", "Late", "Slow", "Small"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "Sekin"
    },
    {
        "id": "q184",
        "question": "Dunyoda nechta qit’a bor?",
        "options": ["4", "5", "6", "7"],
        "correct": 3,
        "category": "general",
        "difficulty": 2,
        "hint": "7 qit’a"
    },
    {
        "id": "q185",
        "question": "Square: 22² nechiga teng?",
        "options": ["484", "424", "544", "444"],
        "correct": 0,
        "category": "math",
        "difficulty": 3,
        "hint": "22×22"
    },
    {
        "id": "q186",
        "question": "Qaysi hayvon tuxum qo‘ymaydi?",
        "options": ["Ilon", "Tovuq", "Pingvin", "Mushuk"],
        "correct": 3,
        "category": "logic",
        "difficulty": 1,
        "hint": "Sut beradi"
    },
    {
        "id": "q187",
        "question": "Qaysi so‘zda 'sh' tovushi bor?",
        "options": ["Ucha", "Mish", "Ona", "Bala"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "M+ish"
    },
    {
        "id": "q188",
        "question": "96 ÷ 8 = ?",
        "options": ["10", "11", "12", "13"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "8×12"
    },
    {
        "id": "q189",
        "question": "Eng katta okean qaysi?",
        "options": ["Atlantika", "Tinch", "Hind", "Shimoliy muz"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "Pacific Ocean"
    },
    {
        "id": "q190",
        "question": "'READ' so‘zida nechta undosh harf bor?",
        "options": ["1", "2", "3", "4"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "R, D"
    },

    {
        "id": "q191",
        "question": "21 × 6 = ?",
        "options": ["106", "116", "126", "136"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "20×6 + 1×6"
    },
    {
        "id": "q192",
        "question": "Qaysi hayvonning bo‘yi eng baland?",
        "options": ["Fil", "Zirafa", "Sher", "Bo‘ri"],
        "correct": 1,
        "category": "general",
        "difficulty": 1,
        "hint": "Bo‘ynini uzun"
    },
    {
        "id": "q193",
        "question": "Qaysi so‘zda eng ko‘p unli harf bor?",
        "options": ["Olma", "Anor", "Aloe", "Gul"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "A-L-O-E"
    },
    {
        "id": "q194",
        "question": "60 − 28 = ?",
        "options": ["30", "32", "34", "36"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "60-30+2"
    },
    {
        "id": "q195",
        "question": "Dunyoda qolganlar ichida eng katta mamlakat?",
        "options": ["Xitoy", "AQSH", "Rossiya", "Kanada"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "Yer maydoni bo‘yicha"
    },
    {
        "id": "q196",
        "question": "Qaysi biri mantiqan mos emas?",
        "options": ["Ko‘k", "Qizil", "Oq", "Shamol"],
        "correct": 3,
        "category": "logic",
        "difficulty": 1,
        "hint": "Rang emas"
    },
    {
        "id": "q197",
        "question": "'PENCIL' so‘zida nechta harf bor?",
        "options": ["4", "5", "6", "7"],
        "correct": 2,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "P-E-N-C-I-L"
    },
    {
        "id": "q198",
        "question": "45 × 2 = ?",
        "options": ["80", "85", "90", "95"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "45+45"
    },
    {
        "id": "q199",
        "question": "Eng baland tog‘ tizmasi?",
        "options": ["Pamir", "Tyan-Shan", "Himolay", "And"],
        "correct": 2,
        "category": "general",
        "difficulty": 2,
        "hint": "Everest shu yerda"
    },
    {
        "id": "q200",
        "question": "'CODE' so‘zining ma’nosi?",
        "options": ["Qonun", "Kod", "Uy", "Daraxt"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "IT sohasida ishlatiladi"
    },

    {
        "id": "q201",
        "question": "32 + 19 = ?",
        "options": ["49", "50", "51", "52"],
        "correct": 2,
        "category": "math",
        "difficulty": 1,
        "hint": "32 + (20 -1)"
    },
    {
        "id": "q202",
        "question": "Qaysi hayvon suvda yashaydi?",
        "options": ["Arslon", "Ayig‘", "Delfin", "Quyon"],
        "correct": 2,
        "category": "logic",
        "difficulty": 1,
        "hint": "Sut emizuvchi bo‘lsa ham suvda yashaydi"
    },
    {
        "id": "q203",
        "question": "Qaysi so‘zda 'ng' tovushi bor?",
        "options": ["Ona", "Tong", "Ota", "Aka"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "Tong"
    },
    {
        "id": "q204",
        "question": "150 ÷ 10 = ?",
        "options": ["10", "15", "20", "25"],
        "correct": 1,
        "category": "math",
        "difficulty": 1,
        "hint": "150/10"
    },
    {
        "id": "q205",
        "question": "Yer atrofini nima o‘rab turadi?",
        "options": ["Suv", "Atmosfera", "Tog‘lar", "Quyosh"],
        "correct": 1,
        "category": "general",
        "difficulty": 2,
        "hint": "Havo qatlami"
    },
    {
        "id": "q206",
        "question": "Qaysi biri mantiqan mos emas?",
        "options": ["Sut", "Suv", "Sharbat", "Kitob"],
        "correct": 3,
        "category": "logic",
        "difficulty": 1,
        "hint": "Ichilmaydi"
    },
    {
        "id": "q207",
        "question": "'MORNING' so‘zi qaysi vaqtni bildiradi?",
        "options": ["Tush", "Kech", "Tong", "Tun"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "Ertalab"
    },
    {
        "id": "q208",
        "question": "12 × 15 = ?",
        "options": ["160", "170", "180", "190"],
        "correct": 2,
        "category": "math",
        "difficulty": 2,
        "hint": "12×(10+5)"
    },
    {
        "id": "q209",
        "question": "Qaysi so‘z 'tez' so‘zining sinonimi?",
        "options": ["Sokin", "Jadal", "Sekin", "Yumshoq"],
        "correct": 1,
        "category": "wordgame",
        "difficulty": 1,
        "hint": "Jadal = tez"
    },
    {
        "id": "q210",
        "question": "Dunyodagi eng katta okean?",
        "options": ["Hind", "Atlantika", "Tinch", "Shimoliy muz"],
        "correct": 2,
        "category": "general",
        "difficulty": 1,
        "hint": "Pacific"
    }




]

async def get_random_question(user_asked_ids: set, difficulty: Optional[int] = None) -> Optional[Dict]:
    """Foydalanuvchiga oldin berilmagan random masala qaytaradi"""
    available = [q for q in QUESTION_BANK if q["id"] not in user_asked_ids]
    
    if difficulty:
        available = [q for q in available if q["difficulty"] == difficulty]
    
    if not available:
        return None
    
    return random.choice(available)

async def get_question_by_id(question_id: str) -> Optional[Dict]:
    """ID orqali masala oladi"""
    for q in QUESTION_BANK:
        if q["id"] == question_id:
            return q
    return None

async def verify_answer(question: Dict, answer_index: int) -> bool:
    """Javobning to'g'ri-noto'g'riligini tekshiradi"""
    return answer_index == question["correct"]

async def get_question_hint(question: Dict) -> str:
    """Masalaning sizga yordamini oladi"""
    return question.get("hint", "Yordamchi ma'lumot yo'q")

async def get_daily_question() -> Dict:
    """Kunlik masalani qaytaradi (har kuni boshqa)"""
    from datetime import datetime
    today = datetime.now().day
    question_index = today % len(QUESTION_BANK)
    return QUESTION_BANK[question_index]

def format_question_for_display(question: Dict) -> tuple[str, list]:
    """Masalani Telegram uchun formatlaydi"""
    text = f"<b>{question['question']}</b>\n\n"
    
    buttons = []
    for idx, option in enumerate(question["options"]):
        buttons.append((f"{chr(65 + idx)}) {option}", idx))
    
    return text, buttons