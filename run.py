import asyncio, threading, os
from app import app, TOKEN
from main import main, WEBAPP_URL
if not TOKEN or not WEBAPP_URL.startswith('https://') or 'github.io' in WEBAPP_URL:
    raise SystemExit('BOT_TOKEN va WEBAPP_URL sozlang; GitHub Pages emas.')
threading.Thread(target=lambda: asyncio.run(main()), daemon=True).start()
from waitress import serve
serve(app, host='0.0.0.0', port=int(os.getenv('PORT','8000')), threads=8)
