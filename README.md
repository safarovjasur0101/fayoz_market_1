# FAYOZ MARKET V5
GitHub Pages emas: ilova va API bitta HTTPS Python serverda ishlaydi.
1. Python 3.11+; pip install -r requirements.txt
2. .env.example nusxasini .env deb saqlang. BOT_TOKEN va WEBAPP_URL (Python hosting HTTPS manzili) kiriting. Tokenni GitHubga yuklamang.
3. Hostingda gunicorn -b 0.0.0.0:$PORT app:app ishga tushiring. DB_PATH doimiy diskdagi market.db fayliga yo‘nalsin. /health manzilini tekshiring.
4. Shu serverda, shu DB_PATH bilan alohida jarayonda python main.py ishga tushiring. Eski bot polling jarayonini to‘xtating.
5. Telegramda /start va xabardagi Marketni ochish tugmasini bosing. Asosiy adminlar: 8576890662 va 6780926919. Ikkalasi ham teng huquqli va o‘chirilmaydi. Admin panel orqali mahsulot qo‘shing.
Buyurtma tasdiqlanganda ombor kamayadi. Onlayn to‘lov yo‘q. Eski V4 bazasiga yangi ustunlar avtomatik qo‘shiladi; eski sotuv tannarxi noma’lum bo‘lsa 0 hisoblanadi. Zaxira nusxa oling.

V6: Oylik hisobot (Toshkent UTC+5), 0–5 dona qolgan mahsulotlar, adminlar bo‘yicha sotuv, eng ko‘p sotilgan mahsulotlar, CSV eksport, qurilmada saqlanadigan sevimlilar. Foyda — yalpi foyda, xarajatlar hisobga olinmaydi. CSV barcha davrni qamraydi. Jonli Telegram sinovi talab qilinadi. Python server va doimiy disk zarur; GitHub Pages yetarli emas.
