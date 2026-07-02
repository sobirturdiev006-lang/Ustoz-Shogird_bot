# 🎓 Ustoz-Shogird Bot

Aiogram 2.x asosida yozilgan Telegram bot — dasturchilar va IT sohasidagi odamlarni bir-biri bilan bog'laydi: ustoz/shogird topish, ish sherigi izlash, xodim yoki ish joyi topish uchun ariza qabul qiladi va admin'ga yuboradi.

## ✨ Imkoniyatlar

Foydalanuvchi 5 ta yo'nalishdan birini tanlaydi:

- 👨‍🏫 **Ustoz kerak** — mentor izlash
- 🎓 **Shogird kerak** — o'quvchi/shogird izlash
- 🤝 **Sherik kerak** — loyiha uchun hamkor izlash
- 👔 **Xodim kerak** — kompaniya uchun xodim izlash
- 💼 **Ish joyi kerak** — ish qidirish

Har bir yo'nalish uchun bot FSM (Finite State Machine) orqali bosqichma-bosqich savol beradi (ism, texnologiya, aloqa, hudud, narx va h.k.), so'ng to'ldirilgan ariza tasdiqlash uchun ko'rsatiladi va admin'ga yuboriladi.

## 🛠 Texnologiyalar

- Python 3
- Aiogram 2.14 — Telegram Bot API framework
- SQLite + `aiosqlite` — foydalanuvchi va guruhlar bazasi
- `environs` — `.env` fayldan sozlamalarni o'qish

## 📁 Loyiha strukturasi

```
ustoz_shogird/
├── app.py                  # Botni ishga tushirish nuqtasi
├── loader.py                # Bot, Dispatcher obyektlari
├── data/
│   └── config.py             # .env'dan sozlamalarni o'qish
├── filters/                  # Custom filterlar (admin, private, group)
├── handlers/
│   └── users/                 # Har bir yo'nalish uchun handler (ustoz, shogird, sherik, xodim, ish_joyi)
├── keyboards/                # Reply va inline klaviaturalar
├── middlewares/               # DB middleware, throttling
├── states/                    # Har bir yo'nalish uchun FSM holatlari
└── utils/                     # DB va yordamchi funksiyalar
```

## ⚙️ O'rnatish

```bash
git clone https://github.com/sobirturdiev006-lang/ustoz_shogird.git
cd ustoz_shogird

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

`.env-shablon` faylidagi namunaga asoslanib, loyiha ildizida **`.env`** faylini yarating:

```
BOT_TOKEN=your_bot_token_from_botfather
ADMINS=123456789,987654321
ip=localhost
```

Botni ishga tushirish:

```bash
python app.py
```

## 🔒 Xavfsizlik eslatmasi

- Bot tokeni faqat `.env` faylida saqlanadi, kodga hardcode qilinmagan.
- `main_database.db` (foydalanuvchi ma'lumotlari bo'lgan baza) `.gitignore`ga qo'shilgan va repo'da saqlanmaydi.

## 📌 Rivojlantirish rejalari

- [ ] Har bir yo'nalish uchun arizalar tarixini admin panelda ko'rish
- [ ] PostgreSQL'ga o'tish (hozircha SQLite)
- [ ] Testlar qo'shish
