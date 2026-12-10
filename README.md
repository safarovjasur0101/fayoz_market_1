# FAYOZ MARKET — FIX

1. GitHub Pages reposiga index.html, config.js va .nojekyll fayllarini asosiy papkaga yuklang. Settings > Pages > main / (root).
2. Python HTTPS hostingga app.py, main.py, index.html, config.js, requirements.txt fayllarini joylang. Doimiy diskda DB_PATH sozlang.
3. Serverda .env.example dan .env yarating, BOT_TOKEN va WEBAPP_URL ni kiriting. WEBAPP_URL=https://safarovjasur0101.github.io/fayoz_market_1/ . Tokenni GitHubga yuklamang.
4. pip install -r requirements.txt; gunicorn -b 0.0.0.0:8000 app:app (hosting portiga moslang).
5. GitHubdagi config.js ichida window.FAYOZ_API_URL qiymatini serverning HTTPS manziliga almashtiring.
6. Serverda alohida jarayonda python main.py ishga tushiring. Bot orqali /start bosing.
Muqobil: GitHub Pages ishlatmasdan WEBAPP_URL ni backend HTTPS manziliga sozlang, serverdagi config.js bo‘sh qolsin.
Jonli Telegram va hosting sinovi kerak. Onlayn to‘lov ulanmagan.
