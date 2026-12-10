# FAYOZ MARKET V2
Xaridor savat orqali buyurtma yuboradi. Admin buyurtmani tasdiqlaganda ombor kamayadi va sotuv yoziladi. Onlayn to‘lov yo‘q. Asosiy admin 8576890662 boshqa adminlarni ID orqali boshqaradi. Eski SQLite bazasi saqlanadi.
## O‘rnatish
1. Python 3.11+ o‘rnating. `pip install -r requirements.txt`.
2. `.env.example` faylidan `.env` nusxa yarating. BotFather tokenini faqat shu maxfiy faylga yozing. Tokenni GitHubga yuklamang.
3. HTTPS domenli Python hostingda `gunicorn -b 0.0.0.0:8000 app:app` ishga tushiring. Hosting portini moslang. SQLite uchun doimiy disk va DB_PATH belgilang. GitHub Pages backendni ishlatmaydi.
4. WEBAPP_URL ga HTTPS manzilni yozing. Alohida jarayonda `python bot.py` ishga tushiring (avvalgi polling botni to‘xtating yoki start handlerni birlashtiring).
5. Telegramda @Fayoz_ustaxona_bot ga /start yuboring. BotFather orqali Menu Button URL ham sozlanishi mumkin.
6. market.db faylini muntazam zaxiralang. .env faylini maxfiy saqlang.
Telegram imzosi serverda tekshiriladi; brauzerda oddiy ochish autentifikatsiyasiz ishlamaydi. Sotuv tarixi UTC vaqtida. Jonli Telegram va hosting sinovi talab qilinadi.
