import secrets, os, sqlite3, hmac, hashlib, time, json, base64
from urllib.parse import parse_qsl
from flask import Flask, request, jsonify, send_from_directory, abort
from dotenv import load_dotenv
load_dotenv()
app=Flask(__name__); app.config['MAX_CONTENT_LENGTH']=5*1024*1024
TOKEN=os.getenv('BOT_TOKEN',''); ADMIN=8576890662; OWNERS={ADMIN,6780926919}
STAFF={int(x) for x in os.getenv('STAFF_IDS','').split(',') if x.strip()}
def db():
 c=sqlite3.connect(os.getenv('DB_PATH','market.db'),timeout=15); c.row_factory=sqlite3.Row; return c
with db() as c:
 c.executescript('CREATE TABLE IF NOT EXISTS products(id INTEGER PRIMARY KEY, name TEXT NOT NULL, price INTEGER NOT NULL, qty INTEGER NOT NULL, photo TEXT NOT NULL DEFAULT "", active INTEGER DEFAULT 1); CREATE TABLE IF NOT EXISTS sales(id INTEGER PRIMARY KEY, name TEXT, price INTEGER, qty INTEGER, uid INTEGER, created TEXT DEFAULT CURRENT_TIMESTAMP);')
with db() as c:
 c.executescript("CREATE TABLE IF NOT EXISTS admins(uid INTEGER PRIMARY KEY); CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY, uid INTEGER, items TEXT, total INTEGER, status TEXT DEFAULT 'pending', created TEXT DEFAULT CURRENT_TIMESTAMP);")
with db() as c:
 for table,col,definition in [('products','category',"TEXT DEFAULT 'Boshqa'"),('products','cost','INTEGER DEFAULT 0'),('sales','cost','INTEGER DEFAULT 0')]:
  if col not in [r[1] for r in c.execute('PRAGMA table_info('+table+')')]: c.execute('ALTER TABLE '+table+' ADD COLUMN '+col+' '+definition)
@app.get('/health')
def health(): return jsonify(ok=True,token_configured=bool(TOKEN))
def is_admin(uid):
 with db() as c: return uid in OWNERS or c.execute('SELECT 1 FROM admins WHERE uid=?',(uid,)).fetchone() is not None
with db() as c:
 c.execute('CREATE TABLE IF NOT EXISTS login_codes(code TEXT PRIMARY KEY, uid INTEGER, expires INTEGER)')
 c.execute('CREATE TABLE IF NOT EXISTS login_sessions(token TEXT PRIMARY KEY, uid INTEGER, expires INTEGER)')
def make_login_code(uid):
 code=secrets.token_urlsafe(18)
 with db() as c:
  c.execute('DELETE FROM login_codes WHERE expires<? OR uid=?',(int(time.time()),uid))
  c.execute('INSERT INTO login_codes VALUES(?,?,?)',(code,uid,int(time.time())+300))
 return code
@app.post('/api/login')
def login():
 if not TOKEN: abort(503)
 code=str((request.get_json(silent=True) or {}).get('code',''))
 with db() as c:
  c.execute('BEGIN IMMEDIATE')
  row=c.execute('SELECT uid FROM login_codes WHERE code=? AND expires>?',(code,int(time.time()))).fetchone()
  if not row: abort(401)
  c.execute('DELETE FROM login_codes WHERE code=?',(code,))
  c.execute('DELETE FROM login_sessions WHERE expires<?',(int(time.time()),))
  token=secrets.token_urlsafe(32)
  c.execute('INSERT INTO login_sessions VALUES(?,?,?)',(token,row['uid'],int(time.time())+3600))
 return jsonify(token=token)
def user():
 if not TOKEN: abort(503)
 session=request.headers.get('X-Fayoz-Session','')
 if session:
  with db() as c: row=c.execute('SELECT uid FROM login_sessions WHERE token=? AND expires>?',(session,int(time.time()))).fetchone()
  if not row: abort(401)
  return row['uid']
 pairs=dict(parse_qsl(request.headers.get('X-Telegram-Data',''),keep_blank_values=True)); sig=pairs.pop('hash',''); check='\n'.join(k+'='+v for k,v in sorted(pairs.items())); key=hmac.new(b'WebAppData',TOKEN.encode(),hashlib.sha256).digest()
 if not hmac.compare_digest(sig,hmac.new(key,check.encode(),hashlib.sha256).hexdigest()): abort(401)
 try:
  if abs(time.time()-int(pairs['auth_date']))>86400: abort(401)
  uid=int(json.loads(pairs['user'])['id'])
 except (KeyError,ValueError,TypeError): abort(401)
 return uid
@app.route('/')
def home(): return send_from_directory(app.root_path,'index.html')
@app.get('/config.js')
def config(): return send_from_directory(app.root_path,'config.js')
@app.after_request
def cors(response):
 if request.headers.get('Origin') == 'https://safarovjasur0101.github.io':
  response.headers['Access-Control-Allow-Origin']='https://safarovjasur0101.github.io'
  response.headers['Access-Control-Allow-Headers']='Content-Type, X-Telegram-Data, X-Fayoz-Session'
  response.headers['Access-Control-Allow-Methods']='GET, POST, DELETE, OPTIONS'
  response.headers['Vary']='Origin'
 return response
@app.get('/api/data')
def data():
 uid=user()
 with db() as c:
  products=[dict(r) for r in c.execute('SELECT * FROM products WHERE active=1 ORDER BY id DESC')]; sales=[dict(r) for r in c.execute('SELECT * FROM sales ORDER BY id DESC LIMIT 100')] if is_admin(uid) else []
  totals=dict(c.execute('SELECT COALESCE(SUM(price*qty),0) revenue, COALESCE(SUM(qty),0) sold, COALESCE(SUM((price-cost)*qty),0) profit FROM sales').fetchone()) if is_admin(uid) else None
 if not is_admin(uid):
  for p in products: p.pop("cost",None)
 return jsonify(products=products,sales=sales,totals=totals,admin=is_admin(uid),owner=uid in OWNERS,can_sell=is_admin(uid) or uid in STAFF)
@app.post('/api/product')
def product():
 if not is_admin(user()): abort(403)
 d=request.get_json(); name=str(d.get('name','')).strip(); photo=d.get('photo','')
 try: price=int(d['price']); qty=int(d['qty']); pid=int(d.get('id') or 0); cost=int(d.get('cost',0)); category=str(d.get('category','Boshqa'))
 except (ValueError,KeyError,TypeError): abort(400)
 if not 0<=cost<=10**10 or category not in ("Quloqchin","Zaryadlovchi","Chexol","Kabel","Boshqa") or not name or len(name)>150 or not 0<=price<=10**10 or not 0<=qty<=10**6: abort(400)
 if photo and (not isinstance(photo,str) or not photo.startswith(('data:image/jpeg;base64,','data:image/png;base64,','data:image/webp;base64,')) or len(photo)>3000000): abort(400)
 with db() as c:
  if pid: c.execute('UPDATE products SET name=?,price=?,qty=?,photo=?,cost=?,category=? WHERE id=? AND active=1',(name,price,qty,photo,cost,category,pid))
  else: c.execute('INSERT INTO products(name,price,qty,photo,cost,category) VALUES(?,?,?,?,?,?)',(name,price,qty,photo,cost,category))
 return jsonify(ok=True)
@app.delete('/api/product/<int:pid>')
def delete(pid):
 if not is_admin(user()): abort(403)
 with db() as c: c.execute('UPDATE products SET active=0 WHERE id=?',(pid,))
 return jsonify(ok=True)
@app.post('/api/sell')
def sell():
 uid=user()
 if not is_admin(uid) and uid not in STAFF: abort(403)
 d=request.get_json()
 try: pid=int(d['id']); qty=int(d['qty'])
 except (ValueError,KeyError,TypeError): abort(400)
 if qty<1: abort(400)
 with db() as c:
  c.execute('BEGIN IMMEDIATE'); p=c.execute('SELECT * FROM products WHERE id=? AND active=1',(pid,)).fetchone()
  if not p or p['qty']<qty: abort(409)
  c.execute('UPDATE products SET qty=qty-? WHERE id=?',(qty,pid)); c.execute('INSERT INTO sales(name,price,qty,uid,cost) VALUES(?,?,?,?,?)',(p['name'],p['price'],qty,uid,p['cost']))
 return jsonify(ok=True)
@app.route('/api/admins',methods=['GET','POST','DELETE'])
def admins():
 if user() not in OWNERS: abort(403)
 with db() as c:
  if request.method!='GET':
   try: uid=int(request.get_json()['uid'])
   except (ValueError,TypeError,KeyError): abort(400)
   if not 0<uid<2**53 or uid in OWNERS: abort(400)
   if request.method=='POST': c.execute('INSERT OR IGNORE INTO admins VALUES(?)',(uid,))
   else: c.execute('DELETE FROM admins WHERE uid=?',(uid,))
  return jsonify(ids=[r[0] for r in c.execute('SELECT uid FROM admins')])
@app.route('/api/orders',methods=['GET','POST'])
def orders():
 uid=user()
 with db() as c:
  if request.method=='GET':
   rows=c.execute('SELECT * FROM orders ORDER BY id DESC' if is_admin(uid) else 'SELECT * FROM orders WHERE uid=? ORDER BY id DESC',() if is_admin(uid) else (uid,))
   return jsonify(orders=[dict(r) for r in rows])
  try:
   raw=request.get_json()['items']; assert isinstance(raw,list) and 0<len(raw)<=100
   counts={}
   for x in raw:
    pid=int(x['id']); n=int(x['qty']); assert 0<n<=1000000
    counts[pid]=counts.get(pid,0)+n
  except (ValueError,TypeError,KeyError,AssertionError): abort(400)
  c.execute('BEGIN IMMEDIATE'); items=[]
  for pid,n in counts.items():
   p=c.execute('SELECT * FROM products WHERE id=? AND active=1',(pid,)).fetchone()
   if not p or p['qty']<n: abort(409)
   items.append(dict(id=pid,name=p['name'],price=p['price'],qty=n))
  total=sum(x['price']*x['qty'] for x in items)
  oid=c.execute('INSERT INTO orders(uid,items,total) VALUES(?,?,?)',(uid,json.dumps(items),total)).lastrowid
  return jsonify(id=oid)
@app.post('/api/orders/<int:oid>')
def order_action(oid):
 uid=user()
 if not is_admin(uid): abort(403)
 action=request.get_json().get('action')
 if action not in ('approved','rejected'): abort(400)
 with db() as c:
  c.execute('BEGIN IMMEDIATE'); o=c.execute('SELECT * FROM orders WHERE id=?',(oid,)).fetchone()
  if not o or o['status']!='pending': abort(409)
  if action=='approved':
   for x in json.loads(o['items']):
    r=c.execute('UPDATE products SET qty=qty-? WHERE id=? AND active=1 AND qty>=?',(x['qty'],x['id'],x['qty']))
    if r.rowcount!=1: abort(409)
    c.execute('INSERT INTO sales(name,price,qty,uid,cost) VALUES(?,?,?,?,?)',(x['name'],x['price'],x['qty'],uid,c.execute('SELECT cost FROM products WHERE id=?',(x['id'],)).fetchone()[0]))
  c.execute('UPDATE orders SET status=? WHERE id=?',(action,oid))
 return jsonify(ok=True)
# V6 reports and inventory
@app.get('/api/report')
def report():
 if not is_admin(user()): abort(403)
 month=request.args.get('month') or time.strftime('%Y-%m',time.gmtime(time.time()+18000))
 import re
 if not re.fullmatch(r'\d{4}-(0[1-9]|1[0-2])',month): abort(400)
 with db() as c:
  where=" WHERE strftime('%Y-%m',created,'+5 hours')=?"
  totals=dict(c.execute('SELECT COALESCE(SUM(price*qty),0) revenue, COALESCE(SUM(qty),0) sold, COALESCE(SUM((price-cost)*qty),0) profit FROM sales'+where,(month,)).fetchone())
  top=[dict(r) for r in c.execute('SELECT name,SUM(qty) qty,SUM(price*qty) revenue FROM sales'+where+' GROUP BY name ORDER BY qty DESC',(month,))]
  staff=[dict(r) for r in c.execute('SELECT uid,SUM(qty) qty,SUM(price*qty) revenue FROM sales'+where+' GROUP BY uid',(month,))]
  low=[dict(r) for r in c.execute('SELECT id,name,qty FROM products WHERE active=1 AND qty<=5 ORDER BY qty')]
 return jsonify(month=month,totals=totals,top=top,staff=staff,low=low)
@app.get('/api/export')
def export():
 if not is_admin(user()): abort(403)
 import csv,io
 out=io.StringIO(); w=csv.writer(out); w.writerow(['Mahsulot','Narx','Soni','Tannarx','Admin','Sana UTC'])
 with db() as c:
  for r in c.execute('SELECT name,price,qty,cost,uid,created FROM sales ORDER BY id DESC'):
   w.writerow([("'"+r[0]) if r[0].startswith(('=','+','-','@','\t','\r')) else r[0],*list(r)[1:]])
 return jsonify(csv=out.getvalue())
if __name__=='__main__': app.run(host='0.0.0.0',port=int(os.getenv('PORT','8000')))
