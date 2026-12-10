# FAYOZ MARKET V4
Tavsiya: frontend va backendni bitta HTTPS Python hostingda ishlating. GitHub Pages shart emas. Bot va server bitta doimiy SQLite bazasidan foydalanishi kerak.
1. Python 3.11+, pip install -r requirements.txt
2. .env.example ni .env qilib nusxalang. BOT_TOKEN va WEBAPP_URL (Python hosting HTTPS manzili) kiriting. Tokenni GitHubga yuklamang.
3. Server: gunicorn -b 0.0.0.0:8000 app:app (hosting portiga moslang). DB_PATH doimiy diskdagi fayl bo‘lsin.
4. Shu muhitda python main.py. Eski bot polling jarayonini to‘xtating.
5. Botga /start yuboring, xabar ichidagi Marketni ochish tugmasini bosing. Asosiy admin 8576890662 bo‘lsa + Mahsulot chiqadi.
GitHub Pages ishlatilsa config.js ichida FAYOZ_API_URL ni backend HTTPS manziliga sozlang, WEBAPP_URL esa Pages manzili bo‘lsin. Backend baribir kerak.
