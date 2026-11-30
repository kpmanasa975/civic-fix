from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, send_from_directory, make_response
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import sqlite3, os, json, uuid, base64, urllib.request, re, csv, io
from datetime import datetime, timedelta
from civic_logic import CATEGORIES, DEPARTMENTS, WORKER_CATEGORY, classify_priority, complaint_reference, parse_complaint_reference, suggest_category, text_similarity

BASE=os.path.dirname(os.path.abspath(__file__))
DB=os.environ.get('JANASEVA_DB_PATH',os.path.join(BASE,'janaseva.db'))
UPLOAD=os.environ.get('JANASEVA_UPLOAD_DIR',os.path.join(BASE,'static','uploads'))
os.makedirs(UPLOAD,exist_ok=True)
APP_ENV=os.environ.get('APP_ENV','development').lower()
SECRET_KEY=os.environ.get('SECRET_KEY')
if APP_ENV=='production' and not SECRET_KEY:
 raise RuntimeError('SECRET_KEY must be configured in production.')
app=Flask(__name__); app.secret_key=SECRET_KEY or 'janaseva-demo-change-this-key'
app.config['MAX_CONTENT_LENGTH']=8*1024*1024
app.config.update(
 SESSION_COOKIE_HTTPONLY=True,
 SESSION_COOKIE_SAMESITE='Lax',
 SESSION_COOKIE_SECURE=APP_ENV=='production'
)

# Seed directory is a starter directory for the demo. Admins can extend it in Location Management.
LOCATION_DATA={
'Bagalkot':{'Bagalkot':['Bagalkot Town'],'Badami':['Badami Town'],'Bilagi':['Bilagi Town'],'Guledgudda':['Guledgudda Town'],'Hungund':['Hungund Town'],'Jamkhandi':['Jamkhandi Town'],'Mudhol':['Mudhol Town']},
'Ballari':{'Ballari':['Ballari Town'],'Kurugodu':['Kurugodu Town'],'Siruguppa':['Siruguppa Town'],'Sandur':['Sandur Town'],'Kudligi':['Kudligi Town'],'Hagaribommanahalli':['Hagaribommanahalli Town']},
'Belagavi':{'Athani':['Athani Town'],'Bailhongal':['Bailhongal Town'],'Belagavi':['Belagavi Town'],'Chikodi':['Chikodi Town'],'Gokak':['Gokak Town'],'Hukkeri':['Hukkeri Town'],'Khanapur':['Khanapur Town'],'Ramdurg':['Ramdurg Town'],'Raybag':['Raybag Town'],'Savadatti':['Savadatti Town']},
'Bengaluru Rural':{'Devanahalli':['Devanahalli Town'],'Doddaballapura':['Doddaballapura Town'],'Hoskote':['Hoskote Town'],'Nelamangala':['Nelamangala Town']},
'Bengaluru Urban':{'Anekal':['Anekal Town'],'Bengaluru East':['KR Puram'],'Bengaluru North':['Yelahanka'],'Bengaluru South':['Uttarahalli']},
'Bidar':{'Aurad':['Aurad Town'],'Basavakalyan':['Basavakalyan Town'],'Bhalki':['Bhalki Town'],'Bidar':['Bidar Town'],'Humnabad':['Humnabad Town']},
'Chamarajanagar':{'Chamarajanagar':['Chamarajanagar Town'],'Gundlupet':['Gundlupet Town'],'Kollegal':['Kollegal Town'],'Yelandur':['Yelandur Town']},
'Chikkaballapur':{'Bagepalli':['Bagepalli Town'],'Chikkaballapur':['Chikkaballapur Town'],'Chintamani':['Chintamani Town'],'Gauribidanur':['Gauribidanur Town'],'Gudibanda':['Gudibanda Town'],'Sidlaghatta':['Sidlaghatta Town']},
'Chikkamagaluru':{'Chikkamagaluru':['Chikkamagaluru Town'],'Kadur':['Kadur Town'],'Koppa':['Koppa Town'],'Mudigere':['Mudigere Town'],'Narasimharajapura':['Narasimharajapura Town'],'Sringeri':['Sringeri Town'],'Tarikere':['Tarikere Town']},
'Chitradurga':{'Challakere':['Challakere Town'],'Chitradurga':['Chitradurga Town'],'Hiriyur':['Hiriyur Town'],'Holalkere':['Holalkere Town'],'Hosadurga':['Hosadurga Town'],'Molakalmuru':['Molakalmuru Town']},
'Dakshina Kannada':{'Bantwal':['Bantwal Town'],'Belthangady':['Belthangady Town'],'Mangaluru':['Mangaluru Town'],'Moodabidri':['Moodabidri Town'],'Puttur':['Puttur Town'],'Sullia':['Sullia Town']},
'Davanagere':{'Channagiri':['Channagiri Town'],'Davanagere':['Davanagere Town'],'Harihar':['Harihar Town'],'Honnali':['Honnali Town'],'Jagalur':['Jagalur Town'],'Nyamathi':['Nyamathi Town']},
'Dharwad':{'Dharwad':['Dharwad Town'],'Hubballi':['Hubballi Town'],'Kalghatgi':['Kalghatgi Town'],'Kundgol':['Kundgol Town'],'Navalgund':['Navalgund Town']},
'Gadag':{'Gadag':['Gadag Town'],'Mundargi':['Mundargi Town'],'Nargund':['Nargund Town'],'Ron':['Ron Town'],'Shirahatti':['Shirahatti Town']},
'Hassan':{'Alur':['Alur Town'],'Arkalgud':['Arkalgud Town'],'Arsikere':['Arsikere Town'],'Belur':['Belur Town'],'Channarayapatna':['Channarayapatna Town'],'Hassan':['Hassan Town'],'Holenarasipura':['Holenarasipura Town'],'Sakleshpur':['Sakleshpur Town']},
'Haveri':{'Byadgi':['Byadgi Town'],'Hangal':['Hangal Town'],'Haveri':['Haveri Town'],'Hirekerur':['Hirekerur Town'],'Ranebennur':['Ranebennur Town'],'Savanur':['Savanur Town'],'Shiggaon':['Shiggaon Town']},
'Kalaburagi':{'Afzalpur':['Afzalpur Town'],'Aland':['Aland Town'],'Chincholi':['Chincholi Town'],'Chittapur':['Chittapur Town'],'Jevargi':['Jevargi Town'],'Kalaburagi':['Kalaburagi Town'],'Sedam':['Sedam Town']},
'Kodagu':{'Madikeri':['Madikeri Town'],'Somwarpet':['Somwarpet Town'],'Virajpet':['Virajpet Town']},
'Kolar':{'Bangarapet':['Bangarapet Town'],'Kolar':['Kolar Town'],'Malur':['Malur Town'],'Mulbagal':['Mulbagal Town'],'Srinivaspur':['Srinivaspur Town']},
'Koppal':{'Gangavathi':['Gangavathi Town'],'Koppal':['Koppal Town'],'Kukanoor':['Kukanoor Town'],'Kushtagi':['Kushtagi Town'],'Yelburga':['Yelburga Town']},
'Mandya':{'Krishnarajpet':['KR Pet Town'],'Maddur':['Maddur Town'],'Malavalli':['Malavalli Town'],'Mandya':['Mandya Town'],'Nagamangala':['Nagamangala Town'],'Pandavapura':['Pandavapura Town'],'Srirangapatna':['Srirangapatna Town']},
'Mysuru':{'Heggadadevankote':['HD Kote Town'],'Hunsur':['Hunsur Town'],'Krishnarajanagara':['KR Nagar Town'],'Mysuru':['Mysuru Town'],'Nanjangud':['Nanjangud Town'],'Periyapatna':['Periyapatna Town'],'T Narasipura':['T Narasipura Town']},
'Raichur':{'Devadurga':['Devadurga Town'],'Lingsugur':['Lingsugur Town'],'Manvi':['Manvi Town'],'Raichur':['Raichur Town'],'Sindhanur':['Sindhanur Town']},
'Ramanagara':{'Channapatna':['Channapatna Town'],'Kanakapura':['Kanakapura Town'],'Magadi':['Magadi Town'],'Ramanagara':['Ramanagara Town']},
'Shimoga':{'Bhadravati':['Bhadravati Town'],'Hosanagara':['Hosanagara Town'],'Sagar':['Sagar Town'],'Shikaripura':['Shikaripura Town'],'Shivamogga':['Shivamogga Town'],'Sorab':['Sorab Town'],'Thirthahalli':['Thirthahalli Town']},
'Tumakuru':{'Chikkanayakanahalli':['CN Halli Town'],'Gubbi':['Gubbi Town'],'Koratagere':['Koratagere Town'],'Kunigal':['Kunigal Town'],'Madhugiri':['Madhugiri Town'],'Pavagada':['Pavagada Town'],'Sira':['Sira Town'],'Tiptur':['Tiptur Town'],'Tumakuru':['Tumakuru Town'],'Turuvekere':['Turuvekere Town']},
'Udupi':{'Brahmavara':['Brahmavara Town'],'Karkala':['Karkala Town'],'Kundapura':['Kundapura Town'],'Udupi':['Udupi Town']},
'Uttara Kannada':{'Ankola':['Ankola Town'],'Bhatkal':['Bhatkal Town'],'Dandeli':['Dandeli Town'],'Haliyal':['Haliyal Town'],'Honnavar':['Honnavar Town'],'Karwar':['Karwar Town'],'Kumta':['Kumta Town'],'Mundgod':['Mundgod Town'],'Siddapur':['Siddapur Town'],'Sirsi':['Sirsi Town'],'Yellapur':['Yellapur Town']},
'Vijayanagara':{'Harapanahalli':['Harapanahalli Town'],'Hoovina Hadagali':['Hadagali Town'],'Hospet':['Hospet Town'],'Kotturu':['Kotturu Town'],'Kudligi':['Kudligi Town'],'Hagaribommanahalli':['Hagaribommanahalli Town']},
'Vijayapura':{'Basavana Bagewadi':['Basavana Bagewadi Town'],'Indi':['Indi Town'],'Muddebihal':['Muddebihal Town'],'Sindagi':['Sindagi Town'],'Vijayapura':['Vijayapura Town']},
'Yadgir':{'Gurmitkal':['Gurmitkal Town'],'Shahapur':['Shahapur Town'],'Shorapur':['Shorapur Town'],'Yadgir':['Yadgir Town']}
}
def db():
 os.makedirs(os.path.dirname(DB) or '.',exist_ok=True)
 c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c

def init():
 c=db(); q=c.cursor()
 q.executescript('''CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE, password TEXT, role TEXT, district TEXT, taluk TEXT, panchayat TEXT, village TEXT, category TEXT, active INTEGER NOT NULL DEFAULT 1);
 CREATE TABLE IF NOT EXISTS complaints(id INTEGER PRIMARY KEY, citizen_id INTEGER, title TEXT, description TEXT, category TEXT, district TEXT, taluk TEXT, panchayat TEXT, village TEXT, address TEXT, status TEXT DEFAULT 'Pending', worker_id INTEGER, created TEXT, deadline TEXT, before_img TEXT, after_img TEXT, feedback TEXT, rating INTEGER, citizen_closed INTEGER DEFAULT 0, duplicate_of INTEGER, extension_status TEXT, extension_reason TEXT, extension_days INTEGER, extension_decided_by INTEGER, extension_decided_at TEXT);
 CREATE TABLE IF NOT EXISTS notifications(id INTEGER PRIMARY KEY, user_id INTEGER, complaint_id INTEGER, message TEXT, created TEXT, seen INTEGER DEFAULT 0);
 CREATE TABLE IF NOT EXISTS community_posts(id INTEGER PRIMARY KEY, author_id INTEGER NOT NULL, department TEXT NOT NULL, district TEXT NOT NULL, taluk TEXT NOT NULL, village TEXT NOT NULL, description TEXT NOT NULL, before_img TEXT, after_img TEXT, created TEXT NOT NULL);
 CREATE TABLE IF NOT EXISTS community_likes(id INTEGER PRIMARY KEY, post_id INTEGER NOT NULL, user_id INTEGER NOT NULL, created TEXT NOT NULL, UNIQUE(post_id,user_id));
 CREATE TABLE IF NOT EXISTS community_comments(id INTEGER PRIMARY KEY, post_id INTEGER NOT NULL, user_id INTEGER NOT NULL, body TEXT NOT NULL, created TEXT NOT NULL);
 CREATE TABLE IF NOT EXISTS departments(name TEXT PRIMARY KEY);
 CREATE TABLE IF NOT EXISTS complaint_categories(name TEXT PRIMARY KEY, department TEXT NOT NULL, worker_category TEXT NOT NULL, active INTEGER NOT NULL DEFAULT 1);
 CREATE TABLE IF NOT EXISTS locations(id INTEGER PRIMARY KEY, district TEXT, taluk TEXT, panchayat TEXT, village TEXT);
 CREATE TABLE IF NOT EXISTS complaint_history(id INTEGER PRIMARY KEY, complaint_id INTEGER NOT NULL, user_id INTEGER, action TEXT NOT NULL, details TEXT DEFAULT '', status TEXT, created TEXT NOT NULL);
 ''')
 notification_columns = {row['name'] for row in q.execute('PRAGMA table_info(notifications)')}
 user_columns={row['name'] for row in q.execute('PRAGMA table_info(users)')}
 if 'active' not in user_columns:
  q.execute('ALTER TABLE users ADD COLUMN active INTEGER NOT NULL DEFAULT 1')
 for column, definition in {
  'category': "TEXT NOT NULL DEFAULT 'complaint'",
  'related_url': "TEXT NOT NULL DEFAULT ''",
 }.items():
  if column not in notification_columns:
   q.execute('ALTER TABLE notifications ADD COLUMN ' + column + ' ' + definition)
 for department in set(DEPARTMENTS.values()):
  q.execute('INSERT OR IGNORE INTO departments(name) VALUES(?)',(department,))
 for category in CATEGORIES:
  q.execute(
   'INSERT OR IGNORE INTO complaint_categories(name,department,worker_category) VALUES(?,?,?)',
   (category,DEPARTMENTS[category],WORKER_CATEGORY[category])
  )
 q.execute('CREATE INDEX IF NOT EXISTS notifications_user_unread ON notifications(user_id, seen, id)')
 q.execute('CREATE INDEX IF NOT EXISTS community_posts_recent ON community_posts(created, id)')
 q.execute('CREATE INDEX IF NOT EXISTS community_comments_post ON community_comments(post_id, id)')
 complaint_columns = {row['name'] for row in q.execute('PRAGMA table_info(complaints)')}
 additions = {
  'priority': "TEXT NOT NULL DEFAULT 'Low'",
  'department': "TEXT NOT NULL DEFAULT 'General civic services'",
  'client_token': 'TEXT',
  'citizen_img': 'TEXT',
  'latitude': 'REAL',
  'longitude': 'REAL',
  'source': "TEXT NOT NULL DEFAULT 'web'",
  'resolution_remarks': "TEXT NOT NULL DEFAULT ''",
 }
 for column, definition in additions.items():
  if column not in complaint_columns:
   q.execute('ALTER TABLE complaints ADD COLUMN ' + column + ' ' + definition)
 q.execute("CREATE UNIQUE INDEX IF NOT EXISTS complaints_client_token ON complaints(client_token) WHERE client_token IS NOT NULL AND client_token != ''")
 q.execute('CREATE INDEX IF NOT EXISTS complaint_history_by_complaint ON complaint_history(complaint_id, id)')
 if APP_ENV!='production' and not q.execute('SELECT id FROM users LIMIT 1').fetchone():
  demos=[('Admin','admin@janaseva.demo','admin123','admin','','','','',''),('Sewage Worker','sewage@janaseva.demo','worker123','worker','','','','','Sewage'),('Street Light Worker','light@janaseva.demo','worker123','worker','','','','','Street Light'),('Water Worker','water@janaseva.demo','worker123','worker','','','','','Water Leakage'),('Road Worker','road@janaseva.demo','worker123','worker','','','','','Road'),('Garbage Worker','garbage@janaseva.demo','worker123','worker','','','','','Garbage')]
  for n,e,p,r,d,t,g,v,cat in demos:q.execute('INSERT INTO users(name,email,password,role,district,taluk,panchayat,village,category) VALUES(?,?,?,?,?,?,?,?,?)',(n,e,generate_password_hash(p),r,d,t,g,v,cat))
 admin_email=os.environ.get('ADMIN_EMAIL','').strip().lower()
 admin_password=os.environ.get('ADMIN_PASSWORD','')
 if APP_ENV=='production' and (not admin_email or not admin_password):
  c.close()
  raise RuntimeError('ADMIN_EMAIL and ADMIN_PASSWORD must be configured in production.')
 if admin_email or admin_password:
  if not admin_email or not admin_password:
   c.close()
   raise RuntimeError('Set both ADMIN_EMAIL and ADMIN_PASSWORD to bootstrap the admin account.')
  if not q.execute("SELECT id FROM users WHERE role='admin' LIMIT 1").fetchone():
   existing=q.execute('SELECT role FROM users WHERE email=?',(admin_email,)).fetchone()
   if existing:
    c.close()
    raise RuntimeError('ADMIN_EMAIL is already registered to a non-admin account.')
   q.execute('INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)',('Admin',admin_email,generate_password_hash(admin_password),'admin'))
 # Create selectable GP/village entries as editable starter data; admin can add official local records.
 if not q.execute('SELECT id FROM locations LIMIT 1').fetchone():
  for d,tals in LOCATION_DATA.items():
   for t,vs in tals.items():
    for v in vs:
     q.execute('INSERT INTO locations(district,taluk,panchayat,village) VALUES(?,?,?,?)',(d,t,'Demo Gram Panchayat',v))
 c.commit(); c.close()

def record_history(c, complaint_id, user_id, action, details='', status=None):
 c.execute(
  'INSERT INTO complaint_history(complaint_id,user_id,action,details,status,created) VALUES(?,?,?,?,?,?)',
  (complaint_id,user_id,action,details,status,datetime.now().isoformat(timespec='minutes'))
 )

def category_options():
 c=db()
 categories=[row['name'] for row in c.execute(
  'SELECT name FROM complaint_categories WHERE active=1 ORDER BY name'
 ).fetchall()]
 c.close()
 return categories

def category_routing(category):
 c=db()
 row=c.execute(
  'SELECT department,worker_category FROM complaint_categories WHERE name=? AND active=1',
  (category,)
 ).fetchone()
 c.close()
 if row:
  return row['department'],row['worker_category']
 return DEPARTMENTS.get(category,'General civic services'),WORKER_CATEGORY.get(category,category)

def match_duplicate(c, payload, category):
 location = tuple(str(payload.get(key, '')).strip().casefold() for key in ('district', 'taluk', 'village'))
 if not all(location):
  return None
 rows = c.execute(
  "SELECT id,duplicate_of,title,description FROM complaints "
  "WHERE lower(district)=? AND lower(taluk)=? AND lower(village)=? "
  "AND category=? AND status!='Closed' ORDER BY id DESC LIMIT 100",
  (*location, category)
 ).fetchall()
 text = (str(payload.get('title') or '') + ' ' + str(payload.get('description') or '')).strip()
 best = None
 for row in rows:
  score = text_similarity(text, row['title'] + ' ' + row['description'])
  if score >= 0.42 and (best is None or score > best[0]):
   best = (score, row)
 if best:
  row = best[1]
  return row['duplicate_of'] or row['id']
 return None

def create_complaint(citizen_id, payload, photo=None, source='web'):
 title = str(payload.get('title') or '').strip()
 description = str(payload.get('description') or '').strip()
 district = str(payload.get('district') or '').strip()
 taluk = str(payload.get('taluk') or '').strip()
 village = str(payload.get('village') or '').strip()
 panchayat = str(payload.get('panchayat') or '').strip()
 address = str(payload.get('address') or '').strip()
 if not description:
  raise ValueError('Describe the issue before submitting.')
 if not all((district, taluk, village)):
  raise ValueError('District, taluk, and village are required.')
 if district not in LOCATION_DATA or taluk not in LOCATION_DATA[district]:
  raise ValueError('Choose a district and taluk from the available lists.')
 if len(title) > 120 or len(description) > 4000 or len(panchayat) > 100 or len(village) > 100 or len(address) > 200:
  raise ValueError('One or more complaint details exceed the allowed length.')
 if not title:
  category_guess, _ = suggest_category(description)
  title = category_guess + ' complaint'
 available_categories=category_options()
 submitted_category = str(payload.get('category') or '').strip()
 category = submitted_category if submitted_category in available_categories else suggest_category(title + ' ' + description)[0]
 if category not in available_categories:
  category='Other'
 if category == 'Other':
  suggested, confidence = suggest_category(title + ' ' + description)
  if confidence and suggested in available_categories:
   category = suggested
 department,worker_category = category_routing(category)
 priority = classify_priority(title + ' ' + description)
 latitude = payload.get('latitude')
 longitude = payload.get('longitude')
 latitude = None if latitude in (None, '') else latitude
 longitude = None if longitude in (None, '') else longitude
 if (latitude is None) != (longitude is None):
  raise ValueError('Provide both location coordinates or neither.')
 try:
  latitude = float(latitude) if latitude is not None else None
  longitude = float(longitude) if longitude is not None else None
 except (TypeError, ValueError):
  raise ValueError('Location coordinates must be valid numbers.')
 if latitude is not None and not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
  raise ValueError('Location coordinates are outside the valid range.')
 client_token = str(payload.get('client_token') or '').strip()[:100] or None
 if source not in ('web', 'voice', 'offline'):
  source = 'web'
 c = db()
 try:
  if client_token:
   existing = c.execute('SELECT id,citizen_id FROM complaints WHERE client_token=?', (client_token,)).fetchone()
   if existing:
    if existing['citizen_id'] == citizen_id:
     return {'id': existing['id'], 'duplicate_of': None, 'created': False}
    client_token = None
  worker = c.execute(
   "SELECT * FROM users WHERE role='worker' AND category=? ORDER BY id LIMIT 1",
   (worker_category,)
  ).fetchone()
  if not worker:
   worker = c.execute("SELECT * FROM users WHERE role='admin' LIMIT 1").fetchone()
  duplicate_of = match_duplicate(c, payload, category)
  deadline = (datetime.now() + timedelta(days=3)).isoformat(timespec='minutes')
  photo_name = None
  if photo and photo.filename:
   extension = os.path.splitext(secure_filename(photo.filename))[1].lower()
   if extension not in {'.jpg', '.jpeg', '.png', '.webp'}:
    raise ValueError('Photo must be JPG, PNG, or WEBP.')
   photo_name = uuid.uuid4().hex + extension
   photo.save(os.path.join(UPLOAD, photo_name))
  cursor = c.execute(
   'INSERT INTO complaints(citizen_id,title,description,category,district,taluk,panchayat,village,address,worker_id,created,deadline,duplicate_of,priority,department,client_token,citizen_img,latitude,longitude,source) '
   'VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
   (citizen_id,title,description,category,district,taluk,panchayat,village,
    address,worker['id'] if worker else None,
    datetime.now().isoformat(timespec='minutes'),deadline,duplicate_of,priority,department,client_token,
    photo_name,latitude,longitude,source)
  )
  complaint_id = cursor.lastrowid
  record_history(c, complaint_id, citizen_id, 'submitted', 'Complaint registered by citizen.', 'Pending')
  if duplicate_of:
   record_history(c, complaint_id, citizen_id, 'grouped', 'Similar open report grouped with ' + complaint_reference(duplicate_of) + '.', 'Pending')
  c.commit()
  notify(citizen_id,complaint_id,'Complaint submitted as '+complaint_reference(complaint_id)+'.','submission',url_for('detail',cid=complaint_id))
  if worker:
   notify(worker['id'], complaint_id, f'New {category} complaint #{complaint_id} assigned in {village}.','assignment',url_for('detail',cid=complaint_id))
  return {'id': complaint_id, 'duplicate_of': duplicate_of, 'created': True}
 except Exception:
  c.rollback()
  raise
 finally:
  c.close()

def verify_after_photo(image_bytes, filename, complaint):
 """Optional OpenAI vision check. Returns (passed, message); manual confirmation is fallback without API key."""
 api_key=os.environ.get('OPENAI_API_KEY')
 if not api_key:
  return True, "AI photo matching is not enabled (OPENAI_API_KEY not set); worker confirmation was recorded."
 ext=os.path.splitext(filename)[1].lower()
 mime={'.jpg':'image/jpeg','.jpeg':'image/jpeg','.png':'image/png','.webp':'image/webp'}.get(ext,'image/jpeg')
 data_url="data:"+mime+";base64,"+base64.b64encode(image_bytes).decode("ascii")
 prompt=("Check whether this AFTER-REPAIR photo plausibly depicts the complaint described below. "
         "Do not require exact visual proof; judge only obvious mismatch. Reply ONLY JSON: "
         '{"match":true/false,"reason":"short reason"}. '
         "Complaint category: "+complaint['category']+". Title: "+complaint['title']+
         ". Description: "+complaint['description']+". Location: "+complaint['village']+".")
 payload={"model":"gpt-4o-mini","messages":[{"role":"user","content":[{"type":"text","text":prompt},{"type":"image_url","image_url":{"url":data_url}}]}],"max_tokens":120}
 req=urllib.request.Request("https://api.openai.com/v1/chat/completions",data=json.dumps(payload).encode(),headers={"Authorization":"Bearer "+api_key,"Content-Type":"application/json"})
 try:
  with urllib.request.urlopen(req,timeout=25) as response: result=json.loads(response.read().decode())
  raw=result["choices"][0]["message"]["content"]
  match=re.search(r"\\{.*?\\}",raw,re.S)
  verdict=json.loads(match.group(0)) if match else {}
  if verdict.get("match") is False:return False,"Photo may not match this complaint: "+str(verdict.get("reason","Please upload relevant evidence."))
  if verdict.get("match") is True:return True,"AI photo relevance check passed."
  return False,"AI could not verify the photo. Please retry or ask the admin."
 except Exception as e:
  return False,"AI photo check failed. Check API key/internet and retry. "+str(e)[:120]

def inspect_completion_image(upload):
 extension=os.path.splitext(secure_filename(upload.filename))[1].lower()
 formats={
  '.jpg': (b'\xff\xd8\xff','image/jpeg'),
  '.jpeg': (b'\xff\xd8\xff','image/jpeg'),
  '.png': (b'\x89PNG\r\n\x1a\n','image/png'),
  '.webp': (b'RIFF','image/webp'),
 }
 if extension not in formats:
  raise ValueError('Photos must be JPG, PNG, or WEBP.')
 stream=upload.stream
 stream.seek(0,os.SEEK_END)
 size=stream.tell()
 stream.seek(0)
 if not size:
  raise ValueError('Selected photo is empty.')
 if size>5*1024*1024:
  raise ValueError('Each work photo must be 5 MB or smaller.')
 header=stream.read(12)
 stream.seek(0)
 signature,mimetype=formats[extension]
 if not header.startswith(signature):
  raise ValueError('Photo contents do not match the selected file type.')
 if extension=='.webp' and header[8:12]!=b'WEBP':
  raise ValueError('Photo contents do not match the selected file type.')
 if upload.mimetype and upload.mimetype not in (mimetype,'application/octet-stream'):
  raise ValueError('Photo contents do not match the selected file type.')
 return size,extension

def notify(uid,cid,msg,category='complaint',related_url=''):
 c=db()
 c.execute(
  'INSERT INTO notifications(user_id,complaint_id,message,created,category,related_url) VALUES(?,?,?,?,?,?)',
  (uid,cid,msg,datetime.now().isoformat(timespec='minutes'),category,related_url)
 )
 c.commit()
 c.close()

def current(): return session.get('uid')
def user():
 if not current(): return None
 c=db(); u=c.execute('SELECT * FROM users WHERE id=? AND active=1',(current(),)).fetchone(); c.close(); return u

@app.context_processor
def shared_template_context():
 current_user=user()
 unread_notification_count=0
 if current_user:
  c=db()
  unread_notification_count=c.execute(
   'SELECT COUNT(*) AS total FROM notifications WHERE user_id=? AND seen=0',
   (current_user['id'],)
  ).fetchone()['total']
  c.close()
 return {'current_user':current_user,'unread_notification_count':unread_notification_count}

@app.route('/')
def home():
 u=user()
 if not u:return render_template('landing.html')
 c=db()
 baseq='SELECT c.*, w.name AS worker_name FROM complaints c LEFT JOIN users w ON w.id=c.worker_id'
 if u['role']=='citizen': rows=c.execute(baseq+' WHERE c.citizen_id=? ORDER BY c.id DESC',(u['id'],)).fetchall()
 elif u['role']=='worker': rows=c.execute(baseq+' WHERE c.worker_id=? ORDER BY c.id DESC',(u['id'],)).fetchall()
 else: rows=c.execute(baseq+' ORDER BY c.id DESC').fetchall()
 notes=c.execute('SELECT * FROM notifications WHERE user_id=? ORDER BY id DESC LIMIT 8',(u['id'],)).fetchall()
 workers=c.execute(
  "SELECT us.*,COUNT(c.id) AS assigned_total,"
  "SUM(CASE WHEN c.status NOT IN ('Closed','Resolved - Awaiting Citizen') THEN 1 ELSE 0 END) AS active_tasks "
  "FROM users us LEFT JOIN complaints c ON c.worker_id=us.id "
  "WHERE us.role='worker' GROUP BY us.id ORDER BY us.name"
 ).fetchall() if u['role']=='admin' else []
 dups=c.execute(
  'SELECT c.id,c.duplicate_of,c.title,c.category,c.village FROM complaints c '
  'WHERE c.duplicate_of IS NOT NULL ORDER BY c.id DESC'
 ).fetchall() if u['role']=='admin' else []
 history_query = (
  'SELECT h.*, c.citizen_id, c.worker_id, c.title, u.name AS actor_name '
  'FROM complaint_history h JOIN complaints c ON c.id=h.complaint_id '
  'LEFT JOIN users u ON u.id=h.user_id'
 )
 if u['role']=='admin':
  activity=c.execute(history_query+' ORDER BY h.id DESC LIMIT 12').fetchall()
 elif u['role']=='worker':
  activity=c.execute(history_query+' WHERE c.worker_id=? ORDER BY h.id DESC LIMIT 8',(u['id'],)).fetchall()
 else:
  activity=c.execute(history_query+' WHERE c.citizen_id=? ORDER BY h.id DESC LIMIT 8',(u['id'],)).fetchall()
 all_rows = rows
 summary = {
  'total': len(all_rows),
  'pending': sum(1 for row in all_rows if row['status']=='Pending'),
  'assigned': sum(1 for row in all_rows if row['status']=='Assigned'),
  'in_progress': sum(1 for row in all_rows if row['status'] in ('In Progress','Reopened')),
  'resolved': sum(1 for row in all_rows if row['status'] in ('Resolved - Awaiting Citizen','Closed')),
  'awaiting_review': sum(1 for row in all_rows if row['status']=='Resolved - Awaiting Citizen'),
  'high': sum(1 for row in all_rows if row['priority']=='High'),
 }
 analytics={}
 if u['role']=='admin':
  analytics={
   'categories':c.execute('SELECT category,COUNT(*) AS total FROM complaints GROUP BY category ORDER BY total DESC').fetchall(),
   'districts':c.execute('SELECT district,COUNT(*) AS total FROM complaints GROUP BY district ORDER BY total DESC LIMIT 8').fetchall(),
   'taluks':c.execute('SELECT taluk,COUNT(*) AS total FROM complaints GROUP BY taluk ORDER BY total DESC LIMIT 8').fetchall(),
   'groups':c.execute('SELECT COALESCE(duplicate_of,id) AS root_id,COUNT(*) AS reports,MAX(category) AS category,MAX(village) AS village FROM complaints GROUP BY COALESCE(duplicate_of,id) HAVING COUNT(*)>1 ORDER BY reports DESC').fetchall(),
  }
 c.close()
 category_rows=[]
 citizen_rows=[]
 if u['role']=='admin':
  c=db()
  category_rows=c.execute('SELECT name,department,worker_category FROM complaint_categories WHERE active=1 ORDER BY name').fetchall()
  citizen_rows=c.execute(
   "SELECT u.id,u.name,u.email,u.district,u.taluk,u.active,COUNT(c.id) AS reports "
   "FROM users u LEFT JOIN complaints c ON c.citizen_id=u.id "
   "WHERE u.role='citizen' GROUP BY u.id ORDER BY u.name LIMIT 100"
  ).fetchall()
  c.close()
 return render_template('dashboard.html',u=u,rows=rows,notes=notes,workers=workers,dups=dups,activity=activity,summary=summary,analytics=analytics,categories=category_options(),category_rows=category_rows,citizen_rows=citizen_rows)

@app.route('/about')
def about():
 return render_template('about.html')

@app.route('/voice')
def voice():
 return render_template('voice.html',categories=category_options())

@app.route('/community')
def community():
 u=user()
 if not u:
  return redirect(url_for('login'))
 filter_district=request.args.get('district','').strip()
 filter_taluk=request.args.get('taluk','').strip()
 filter_village=request.args.get('village','').strip()
 if filter_district and filter_district not in LOCATION_DATA:
  return ('Unknown district filter.',400)
 if filter_taluk and (not filter_district or filter_taluk not in LOCATION_DATA[filter_district]):
  return ('Choose a taluk from the selected district.',400)
 if len(filter_village)>100:
  return ('Village filter is too long.',400)
 c=db()
 conditions=[]
 parameters=[u['id']]
 if filter_district:
  conditions.append('lower(p.district)=lower(?)')
  parameters.append(filter_district)
 if filter_taluk:
  conditions.append('lower(p.taluk)=lower(?)')
  parameters.append(filter_taluk)
 if filter_village:
  conditions.append('lower(p.village)=lower(?)')
  parameters.append(filter_village)
 filter_sql=(' WHERE '+' AND '.join(conditions)) if conditions else ''
 posts=c.execute(
  'SELECT p.*,u.name AS author_name,u.role AS author_role,'
  '(SELECT COUNT(*) FROM community_likes l WHERE l.post_id=p.id) AS like_count,'
  'EXISTS(SELECT 1 FROM community_likes l WHERE l.post_id=p.id AND l.user_id=?) AS liked '
  'FROM community_posts p JOIN users u ON u.id=p.author_id'+filter_sql+' ORDER BY p.id DESC LIMIT 100',
  parameters
 ).fetchall()
 post_ids=[post['id'] for post in posts]
 comments={}
 if post_ids:
  placeholders=','.join('?' for _ in post_ids)
  comment_rows=c.execute(
   'SELECT cm.id,cm.post_id,cm.body,cm.created,us.name AS author_name '
   'FROM community_comments cm JOIN users us ON us.id=cm.user_id '
   'WHERE cm.post_id IN ('+placeholders+') ORDER BY cm.id',
   post_ids
  ).fetchall()
  for comment in comment_rows:
   comments.setdefault(comment['post_id'],[]).append(comment)
 c.close()
 return render_template(
  'community.html',u=u,posts=posts,comments=comments,
  filter={'district':filter_district,'taluk':filter_taluk,'village':filter_village},
  districts=sorted(LOCATION_DATA.keys()),
  taluks=sorted(LOCATION_DATA.get(filter_district,{}).keys())
 )

@app.route('/community/posts',methods=['POST'])
def create_community_post():
 u=user()
 if not u or u['role'] not in ('worker','admin'):
  return jsonify({'error':'Only municipal workers and administrators can publish work updates.'}),403
 description=request.form.get('description','').strip()
 district=request.form.get('district',u['district'] or '').strip()
 taluk=request.form.get('taluk',u['taluk'] or '').strip()
 village=request.form.get('village',u['village'] or '').strip()
 before=request.files.get('before_img')
 after=request.files.get('after_img')
 if not description or len(description)>2000:
  return jsonify({'error':'Write a description of up to 2000 characters.'}),400
 if district not in LOCATION_DATA or taluk not in LOCATION_DATA[district] or not village or len(village)>100:
  return jsonify({'error':'Choose a valid district and taluk, and enter a village.'}),400
 allowed={'.jpg','.jpeg','.png','.webp'}
 image_files=(before,after)
 for image in image_files:
  if image and image.filename and os.path.splitext(secure_filename(image.filename))[1].lower() not in allowed:
   return jsonify({'error':'Photos must be JPG, PNG or WEBP.'}),400
 names=[]
 for image in image_files:
  if image and image.filename:
   extension=os.path.splitext(secure_filename(image.filename))[1].lower()
   name=uuid.uuid4().hex+extension
   image.save(os.path.join(UPLOAD,name))
   names.append(name)
  else:
   names.append(None)
 department=(u['category'] if u['role']=='worker' else request.form.get('department','Municipal services')).strip()
 if not department or len(department)>100:
  return jsonify({'error':'Enter a valid department name.'}),400
 created=datetime.now().isoformat(timespec='minutes')
 c=db()
 cursor=c.execute(
  'INSERT INTO community_posts(author_id,department,district,taluk,village,description,before_img,after_img,created) '
  'VALUES(?,?,?,?,?,?,?,?,?)',
  (u['id'],department,district,taluk,village,description,names[0],names[1],created)
 )
 post_id=cursor.lastrowid
 c.commit()
 recipients=c.execute(
  "SELECT id FROM users WHERE role='citizen' AND lower(district)=lower(?) AND id!=?",
  (district,u['id'])
 ).fetchall()
 c.close()
 for recipient in recipients:
  notify(recipient['id'],None,'New civic improvement update in '+village+'.','community',url_for('community'))
 return jsonify({'id':post_id,'created':created,'message':'Work update published.'}),201

@app.route('/community/posts/<int:post_id>/like',methods=['POST'])
def toggle_community_like(post_id):
 u=user()
 if not u:
  return jsonify({'error':'Sign in to like community updates.'}),401
 c=db()
 if not c.execute('SELECT id FROM community_posts WHERE id=?',(post_id,)).fetchone():
  c.close()
  return jsonify({'error':'Community post not found.'}),404
 existing=c.execute(
  'SELECT id FROM community_likes WHERE post_id=? AND user_id=?',
  (post_id,u['id'])
 ).fetchone()
 if existing:
  c.execute('DELETE FROM community_likes WHERE id=?',(existing['id'],))
  liked=False
 else:
  c.execute(
   'INSERT INTO community_likes(post_id,user_id,created) VALUES(?,?,?)',
   (post_id,u['id'],datetime.now().isoformat(timespec='minutes'))
  )
  liked=True
 count=c.execute('SELECT COUNT(*) AS total FROM community_likes WHERE post_id=?',(post_id,)).fetchone()['total']
 c.commit()
 c.close()
 return jsonify({'liked':liked,'count':count})

@app.route('/community/posts/<int:post_id>/comments',methods=['POST'])
def add_community_comment(post_id):
 u=user()
 if not u:
  return jsonify({'error':'Sign in to comment.'}),401
 body=request.form.get('body','').strip()
 if not body or len(body)>1000:
  return jsonify({'error':'Write a comment of up to 1000 characters.'}),400
 c=db()
 post=c.execute('SELECT id,author_id FROM community_posts WHERE id=?',(post_id,)).fetchone()
 if not post:
  c.close()
  return jsonify({'error':'Community post not found.'}),404
 created=datetime.now().isoformat(timespec='minutes')
 cursor=c.execute(
  'INSERT INTO community_comments(post_id,user_id,body,created) VALUES(?,?,?,?)',
  (post_id,u['id'],body,created)
 )
 comment_id=cursor.lastrowid
 c.commit()
 c.close()
 if post['author_id']!=u['id']:
  notify(post['author_id'],None,'New comment on your civic improvement update.','community',url_for('community'))
 return jsonify({'id':comment_id,'author':u['name'],'body':body,'created':created}),201

@app.route('/notifications')
def notification_center():
 u=user()
 if not u:
  return redirect(url_for('login'))
 c=db()
 notes=c.execute(
  'SELECT * FROM notifications WHERE user_id=? ORDER BY id DESC LIMIT 200',
  (u['id'],)
 ).fetchall()
 unread=c.execute(
  'SELECT COUNT(*) AS total FROM notifications WHERE user_id=? AND seen=0',
  (u['id'],)
 ).fetchone()['total']
 c.close()
 return render_template('notifications.html',u=u,notes=notes,unread=unread)

@app.route('/notifications/<int:notification_id>/read',methods=['POST'])
def mark_notification_read(notification_id):
 u=user()
 if not u:
  return ('Forbidden',403)
 c=db()
 note=c.execute(
  'SELECT id,related_url FROM notifications WHERE id=? AND user_id=?',
  (notification_id,u['id'])
 ).fetchone()
 if not note:
  c.close()
  return ('Not found',404)
 c.execute('UPDATE notifications SET seen=1 WHERE id=? AND user_id=?',(notification_id,u['id']))
 c.commit()
 c.close()
 return redirect(note['related_url'] or url_for('notification_center'))

@app.route('/notifications/read-all',methods=['POST'])
def mark_all_notifications_read():
 u=user()
 if not u:
  return ('Forbidden',403)
 c=db()
 c.execute('UPDATE notifications SET seen=1 WHERE user_id=?',(u['id'],))
 c.commit()
 c.close()
 return redirect(url_for('notification_center'))

@app.route('/admin/notifications',methods=['POST'])
def admin_announcement():
 u=user()
 if not u or u['role']!='admin':
  return ('Forbidden',403)
 message=request.form.get('message','').strip()
 audience=request.form.get('audience','all')
 audiences={'all':('citizen','worker'),'citizens':('citizen',),'workers':('worker',)}
 if not message or len(message)>500 or audience not in audiences:
  flash('Enter an announcement of up to 500 characters and choose a valid audience.')
  return redirect(url_for('home'))
 placeholders=','.join('?' for _ in audiences[audience])
 c=db()
 recipients=c.execute(
  'SELECT id FROM users WHERE active=1 AND role IN ('+placeholders+')',
  audiences[audience]
 ).fetchall()
 created=datetime.now().isoformat(timespec='minutes')
 c.executemany(
  'INSERT INTO notifications(user_id,complaint_id,message,created,seen,category,related_url) VALUES(?,NULL,?,?,0,?,?)',
  [(row['id'],message,created,'announcement',url_for('notification_center')) for row in recipients]
 )
 c.commit()
 c.close()
 flash('Announcement sent to {} active account(s).'.format(len(recipients)))
 return redirect(url_for('home'))

@app.route('/profile',methods=['GET','POST'])
def profile():
 u=user()
 if not u:
  return redirect(url_for('login'))
 if request.method=='POST':
  name=request.form.get('name','').strip()
  if not name or len(name)>100:
   flash('Enter a name of no more than 100 characters.')
   return render_template('profile.html',u=u)
  c=db()
  if u['role']=='citizen':
   district=request.form.get('district','').strip()
   taluk=request.form.get('taluk','').strip()
   village=request.form.get('village','').strip()
   panchayat=request.form.get('panchayat','').strip()
   if district not in LOCATION_DATA or taluk not in LOCATION_DATA[district] or not village or len(village)>100 or len(panchayat)>100:
    c.close()
    flash('Choose a valid district and taluk, and enter a village.')
    return render_template('profile.html',u=u)
   c.execute(
    'UPDATE users SET name=?,district=?,taluk=?,panchayat=?,village=? WHERE id=?',
    (name,district,taluk,panchayat,village,u['id'])
   )
  else:
   c.execute('UPDATE users SET name=? WHERE id=?',(name,u['id']))
  c.commit()
  c.close()
  flash('Profile updated.')
  return redirect(url_for('profile'))
 return render_template('profile.html',u=u)

@app.route('/register',methods=['GET','POST'])
def register():
 if request.method=='POST':
  f=request.form
  name=f.get('name','').strip()
  email=f.get('email','').strip().lower()
  password=f.get('password','')
  district=f.get('district','').strip()
  taluk=f.get('taluk','').strip()
  village=f.get('village','').strip()
  if not name or len(name)>100 or '@' not in email or len(email)>254 or len(password)<6:
   flash('Enter a valid name and email, and use a password with at least 6 characters.')
   return render_template('auth.html',mode='register')
  if district not in LOCATION_DATA or taluk not in LOCATION_DATA[district] or not village or len(village)>100 or len(f.get('panchayat','').strip())>100:
   flash('Choose a valid district and taluk, and enter your village.')
   return render_template('auth.html',mode='register')
  c=db()
  try:
   c.execute('INSERT INTO users(name,email,password,role,district,taluk,panchayat,village) VALUES(?,?,?,?,?,?,?,?)',(name,email,generate_password_hash(password),'citizen',district,taluk,f.get('panchayat','').strip(),village))
   c.commit(); uid=c.execute('SELECT id FROM users WHERE email=?',(email,)).fetchone()['id']; session['uid']=uid; flash('Account created successfully.'); return redirect(url_for('home'))
  except sqlite3.IntegrityError: flash('Email already registered.')
  finally:c.close()
 return render_template('auth.html',mode='register')

@app.route('/login',methods=['GET','POST'])
def login():
 if request.method=='POST':
  c=db(); u=c.execute('SELECT * FROM users WHERE email=? AND active=1',(request.form['email'].lower(),)).fetchone(); c.close()
  if u and check_password_hash(u['password'],request.form['password']): session['uid']=u['id']; return redirect(url_for('home'))
  flash('Invalid email or password.')
 return render_template('auth.html',mode='login')
@app.route('/logout')
def logout():session.clear();return redirect(url_for('login'))

@app.route('/api/districts')
def districts(): return jsonify(sorted(LOCATION_DATA.keys()))
@app.route('/api/taluks/<district>')
def taluks(district): return jsonify(sorted(LOCATION_DATA.get(district,{}).keys()))

@app.route('/api/reverse-geocode')
def reverse_geocode():
 try:
  latitude=float(request.args.get('latitude',''))
  longitude=float(request.args.get('longitude',''))
 except (TypeError,ValueError):
  return jsonify({'error':'Valid latitude and longitude are required.'}),400
 if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):
  return jsonify({'error':'Coordinates are outside the valid range.'}),400
 url='https://nominatim.openstreetmap.org/reverse?format=jsonv2&addressdetails=1&accept-language=en&lat={}&lon={}'.format(latitude,longitude)
 req=urllib.request.Request(url,headers={'User-Agent':'Civic-Fix/2.0 (community civic complaint prototype)'})
 try:
  with urllib.request.urlopen(req,timeout=8) as response:
   result=json.loads(response.read().decode())
 except Exception:
  return jsonify({
   'address':'',
   'district':'',
   'taluk':'',
   'village':'',
   'fallback':True,
   'message':'Address lookup is unavailable. Coordinates were added; enter or verify the area manually.'
  }),200
 address=result.get('address') or {}
 district=str(address.get('state_district') or address.get('district') or address.get('county') or '').strip()
 district=re.sub(r'\s+(district|zilla)$','',district,flags=re.I).strip()
 taluk=str(address.get('county') or address.get('taluk') or address.get('subdistrict') or '').strip()
 taluk=re.sub(r'\s+(taluk|tq|taluka)$','',taluk,flags=re.I).strip()
 district_match=next((name for name in LOCATION_DATA if name.casefold()==district.casefold()), '')
 taluk_match=''
 if district_match:
  taluk_match=next((name for name in LOCATION_DATA[district_match] if name.casefold()==taluk.casefold()), '')
 village=str(address.get('village') or address.get('town') or address.get('hamlet') or address.get('suburb') or address.get('municipality') or '').strip()
 display_address=str(result.get('display_name') or '').strip()
 return jsonify({
  'address':display_address,
  'district':district_match,
  'taluk':taluk_match,
  'village':village,
  'fallback':False
 })

@app.route('/api/suggest',methods=['POST'])
def suggest():
 payload=request.get_json(silent=True)
 if not isinstance(payload,dict):
  return jsonify({'error':'Expected suggestion text.'}),400
 text=str(payload.get('text') or '')
 if len(text)>4000:
  return jsonify({'error':'Suggestion text is too long.'}),400
 category,confidence=suggest_category(text)
 return jsonify({'category':category,'confidence':confidence,'priority':classify_priority(text)})

@app.route('/api/complaints',methods=['POST'])
def api_create_complaint():
 u=user()
 if not u or u['role']!='citizen':
  return jsonify({'error':'Sign in as a citizen before submitting.'}),401
 payload=request.get_json(silent=True) if request.is_json else request.form
 if payload is None or not hasattr(payload,'get'):
  return jsonify({'error':'Expected complaint details.'}),400
 try:
  result=create_complaint(u['id'],payload,request.files.get('photo'),str(payload.get('source','web')))
 except ValueError as error:
  return jsonify({'error':str(error)}),400
 result['reference']=complaint_reference(result['id'])
 return jsonify(result),201 if result['created'] else 200

@app.route('/api/complaints/track')
def api_track_complaint():
 u=user()
 if not u:
  return jsonify({'error':'Sign in to track your complaints.'}),401
 complaint_id=parse_complaint_reference(request.args.get('reference'))
 if complaint_id is None:
  return jsonify({'error':'Enter a complaint ID such as CF-000123.'}),400
 c=db()
 complaint=c.execute(
  'SELECT c.*,w.name AS worker_name FROM complaints c LEFT JOIN users w ON w.id=c.worker_id WHERE c.id=?',
  (complaint_id,)
 ).fetchone()
 if not complaint:
  c.close()
  return jsonify({'error':'No complaint found with that ID.'}),404
 if u['role']=='citizen' and complaint['citizen_id']!=u['id'] or u['role']=='worker' and complaint['worker_id']!=u['id']:
  c.close()
  return jsonify({'error':'This complaint is not available in your account.'}),404
 history=c.execute(
  'SELECT action,details,status,created FROM complaint_history WHERE complaint_id=? ORDER BY id',
  (complaint_id,)
 ).fetchall()
 c.close()
 return jsonify({
  'reference':complaint_reference(complaint['id']),
  'title':complaint['title'],
  'category':complaint['category'],
  'status':complaint['status'],
  'priority':complaint['priority'],
  'district':complaint['district'],
  'taluk':complaint['taluk'],
  'village':complaint['village'],
  'worker':complaint['worker_name'],
  'history':[dict(row) for row in history],
 })

@app.route('/api/complaints/mine')
def api_my_complaints():
 u=user()
 if not u:
  return jsonify({'error':'Sign in to see complaint information.'}),401
 c=db()
 if u['role']=='citizen':
  rows=c.execute(
   'SELECT id,title,status,category,village,taluk,created FROM complaints WHERE citizen_id=? ORDER BY id DESC LIMIT 50',
   (u['id'],)
  ).fetchall()
 elif u['role']=='worker':
  rows=c.execute(
   'SELECT id,title,status,category,village,taluk,created FROM complaints WHERE worker_id=? ORDER BY id DESC LIMIT 50',
   (u['id'],)
  ).fetchall()
 else:
  rows=c.execute(
   'SELECT id,title,status,category,village,taluk,created FROM complaints ORDER BY id DESC LIMIT 50'
  ).fetchall()
 c.close()
 return jsonify({
  'complaints':[{
   'reference':complaint_reference(row['id']),
   'title':row['title'],
   'status':row['status'],
   'category':row['category'],
   'village':row['village'],
   'taluk':row['taluk'],
   'created':row['created']
  } for row in rows]
 })

@app.route('/api/notifications')
def api_notifications():
 u=user()
 if not u:
  return jsonify({'error':'Sign in to hear your notifications.'}),401
 c=db()
 unread=c.execute(
  'SELECT COUNT(*) AS total FROM notifications WHERE user_id=? AND seen=0',
  (u['id'],)
 ).fetchone()['total']
 rows=c.execute(
  'SELECT category,message,created,seen FROM notifications WHERE user_id=? ORDER BY id DESC LIMIT 10',
  (u['id'],)
 ).fetchall()
 c.close()
 return jsonify({'unread':unread,'notifications':[dict(row) for row in rows]})
@app.route('/complaint',methods=['GET','POST'])
def complaint():
 u=user()
 if not u or u['role']!='citizen':return redirect(url_for('login'))
 if request.method=='POST':
  try:
   result=create_complaint(u['id'],request.form,request.files.get('photo'),'web')
  except ValueError as error:
   flash(str(error))
   return render_template('complaint.html',categories=category_options())
  reference=complaint_reference(result['id'])
  message='Complaint submitted. Reference: '+reference+'.'
  if result['duplicate_of']:
   message+=' Grouped with similar report '+complaint_reference(result['duplicate_of'])+'.'
  flash(message)
  return redirect(url_for('home'))
 return render_template('complaint.html',categories=category_options())

@app.route('/complaint/<int:cid>')
def detail(cid):
 u=user()
 if not u:return redirect(url_for('login'))
 c=db()
 r=c.execute('SELECT c.*,u.name citizen_name,w.name worker_name FROM complaints c LEFT JOIN users u ON u.id=c.citizen_id LEFT JOIN users w ON w.id=c.worker_id WHERE c.id=?',(cid,)).fetchone()
 if not r:
  c.close()
  return ('Not found',404)
 if u['role']=='citizen' and r['citizen_id']!=u['id']:
  c.close()
  return ('Forbidden',403)
 if u['role']=='worker' and r['worker_id']!=u['id']:
  c.close()
  return ('Forbidden',403)
 history=c.execute(
  'SELECT h.*,u.name AS actor_name FROM complaint_history h LEFT JOIN users u ON u.id=h.user_id WHERE h.complaint_id=? ORDER BY h.id DESC',
  (cid,)
 ).fetchall()
 completed_at=next((event['created'] for event in history if event['action']=='work_submitted'),None)
 workers=c.execute("SELECT id,name,category FROM users WHERE role='worker' ORDER BY name").fetchall() if u['role']=='admin' else []
 c.close()
 response=make_response(render_template('detail.html',u=u,r=r,history=history,categories=category_options(),workers=workers,completed_at=completed_at))
 response.headers['Cache-Control']='private, no-store'
 return response

@app.route('/worker/<int:cid>/complete',methods=['POST'])
def complete(cid):
 u=user()
 if not u or u['role']!='worker':return ('Forbidden',403)
 def response(message,status=400,success=False):
  if request.headers.get('X-Requested-With')=='XMLHttpRequest':
   if success:
    flash(message)
    return jsonify({'message':message,'redirect_url':url_for('detail',cid=cid)}),status
   return jsonify({'error':message}),status
  flash(message)
  return redirect(url_for('detail',cid=cid))

 before=request.files.get('before_img')
 before=before if before and before.filename else None
 after=request.files.get('after_img')
 if not after or not after.filename:return response('Upload an after-work photo.')
 if request.form.get('photo_confirm')!='yes':return response('Please confirm that the uploaded photos belong to this complaint.')
 remarks=request.form.get('remarks','').strip()
 if not remarks or len(remarks)>1000:return response('Enter work remarks of no more than 1,000 characters.')
 c=db()
 r=c.execute('SELECT * FROM complaints WHERE id=? AND worker_id=?',(cid,u['id'])).fetchone()
 if not r:c.close();return ('Forbidden',403)
 if r['status'] in ('Closed','Resolved - Awaiting Citizen'):
  c.close()
  return response('This complaint is already submitted for citizen verification.',409)
 uploads=[file for file in (before,after) if file]
 try:
  sizes=[inspect_completion_image(file)[0] for file in uploads]
  if sum(sizes)>7*1024*1024:
   raise ValueError('The combined work photos must be 7 MB or smaller.')
 except ValueError as error:
  c.close()
  return response(str(error))
 after_bytes=after.stream.read()
 after.stream.seek(0)
 passed,reason=verify_after_photo(after_bytes,secure_filename(after.filename),r)
 if not passed:
  c.close()
  return response(reason,422)

 saved_paths=[]
 before_name=r['before_img']
 try:
  if before:
   before_name=f'{uuid.uuid4().hex}{inspect_completion_image(before)[1]}'
   before_path=os.path.join(UPLOAD,before_name)
   before.stream.seek(0)
   before.save(before_path)
   saved_paths.append(before_path)
  after_name=f'{uuid.uuid4().hex}{inspect_completion_image(after)[1]}'
  after_path=os.path.join(UPLOAD,after_name)
  after.stream.seek(0)
  after.save(after_path)
  saved_paths.append(after_path)
  c.execute(
   "UPDATE complaints SET before_img=?,after_img=?,status='Resolved - Awaiting Citizen',extension_status=NULL,resolution_remarks=? WHERE id=?",
   (before_name,after_name,remarks,cid)
  )
  record_history(c,cid,u['id'],'work_submitted','Evidence submitted for citizen review. '+remarks,'Resolved - Awaiting Citizen')
  c.commit()
 except (OSError,sqlite3.Error):
  c.rollback()
  for path in saved_paths:
   if os.path.isfile(path):
    os.remove(path)
  c.close()
  raise
 citizen=r['citizen_id']
 c.close()
 notify(citizen,cid,f'Complaint #{cid} marked resolved. Please review and close or reopen it.','resolution',url_for('detail',cid=cid))
 return response('Work marked complete. Citizen verification is now required.',200,True)

@app.route('/complaint/<int:cid>/review',methods=['POST'])
def review(cid):
 u=user()
 if not u or u['role']!='citizen':return ('Forbidden',403)
 f=request.form
 decision=f.get('decision','')
 feedback=f.get('feedback','').strip()
 try:
  rating=int(f.get('rating','5'))
 except ValueError:
  flash('Choose a valid rating.')
  return redirect(url_for('detail',cid=cid))
 if decision not in ('close','reopen') or not feedback or len(feedback)>1000 or not 1<=rating<=5:
  flash('Enter feedback, choose a rating, and select a valid review decision.')
  return redirect(url_for('detail',cid=cid))
 c=db();r=c.execute('SELECT * FROM complaints WHERE id=? AND citizen_id=?',(cid,u['id'])).fetchone()
 if not r:c.close();return ('Forbidden',403)
 if r['status']!='Resolved - Awaiting Citizen':c.close();flash('This complaint is not awaiting your review.');return redirect(url_for('detail',cid=cid))
 if decision=='close':
  c.execute("UPDATE complaints SET status='Closed',citizen_closed=1,feedback=?,rating=? WHERE id=?",(feedback,rating,cid));msg=f'Citizen confirmed and closed complaint #{cid}.'
  record_history(c,cid,u['id'],'citizen_closed',feedback,'Closed')
 else:
  c.execute("UPDATE complaints SET status='Reopened',citizen_closed=0,feedback=?,rating=NULL WHERE id=?",(feedback,cid));msg=f'Citizen reopened complaint #{cid}; please rework.'
  record_history(c,cid,u['id'],'reopened',feedback,'Reopened')
 worker=r['worker_id'];c.commit();c.close();
 if worker:notify(worker,cid,msg,'status',url_for('detail',cid=cid))
 flash('Your review has been saved.');return redirect(url_for('home'))

@app.route('/worker/<int:cid>/extension',methods=['POST'])
def extension(cid):
 u=user()
 if not u or u['role']!='worker':return ('Forbidden',403)
 f=request.form
 reason=f.get('reason','').strip()
 try:
  days=int(f.get('days',1))
 except ValueError:
  flash('Choose a valid number of extension days.')
  return redirect(url_for('detail',cid=cid))
 if not reason or len(reason)>1000:
  flash('Enter an extension reason of no more than 1000 characters.')
  return redirect(url_for('detail',cid=cid))
 days=max(1,min(7,days))
 c=db();r=c.execute('SELECT * FROM complaints WHERE id=? AND worker_id=?',(cid,u['id'])).fetchone()
 if not r:c.close();return ('Forbidden',403)
 if r['status'] in ('Resolved - Awaiting Citizen','Closed'):c.close();flash('Extension is unavailable after work completion.');return redirect(url_for('detail',cid=cid))
 if r['extension_status']=='Pending':c.close();flash('An extension request is already pending.');return redirect(url_for('detail',cid=cid))
 c.execute("UPDATE complaints SET extension_status='Pending',extension_reason=?,extension_days=? WHERE id=?",(reason,days,cid)); admins=[x['id'] for x in c.execute("SELECT id FROM users WHERE role='admin'").fetchall()];c.commit();c.close()
 for aid in admins:notify(aid,cid,f'Worker requested {days}-day deadline extension for complaint #{cid}.','task',url_for('detail',cid=cid))
 flash('Extension request sent to admin.');return redirect(url_for('detail',cid=cid))

@app.route('/admin/extension/<int:cid>/<decision>',methods=['POST'])
def decide_extension(cid,decision):
 u=user()
 if not u or u['role']!='admin' or decision not in ('approve','reject'):return ('Forbidden',403)
 c=db();r=c.execute('SELECT * FROM complaints WHERE id=?',(cid,)).fetchone()
 if not r or r['status'] in ('Resolved - Awaiting Citizen','Closed'):c.close();flash('Cannot change extension after completion.');return redirect(url_for('home'))
 if decision=='approve':
  newdeadline=(datetime.fromisoformat(r['deadline'])+timedelta(days=r['extension_days'] or 1)).isoformat(timespec='minutes');c.execute("UPDATE complaints SET deadline=?,extension_status='Approved',extension_decided_by=?,extension_decided_at=? WHERE id=?",(newdeadline,u['id'],datetime.now().isoformat(timespec='minutes'),cid)); msg=f'Extension approved for complaint #{cid}. New deadline: {newdeadline}.'
 else:c.execute("UPDATE complaints SET extension_status='Rejected',extension_decided_by=?,extension_decided_at=? WHERE id=?",(u['id'],datetime.now().isoformat(timespec='minutes'),cid));msg=f'Extension rejected for complaint #{cid}.'
 worker=r['worker_id'];c.commit();c.close();
 if worker:notify(worker,cid,msg,'task',url_for('detail',cid=cid))
 flash('Extension decision saved.');return redirect(url_for('home'))


@app.route('/admin/workers',methods=['POST'])
def add_worker():
 u=user()
 if not u or u['role']!='admin':return ('Forbidden',403)
 f=request.form
 name=f.get('name','').strip()
 email=f.get('email','').strip().lower()
 password=f.get('password','')
 category=f.get('category','')
 if f.get('password')!=f.get('confirm'):flash('Passwords do not match.');return redirect(url_for('home'))
 if len(password)<6 or len(password)>200:flash('Worker password must be between 6 and 200 characters.');return redirect(url_for('home'))
 if not name or len(name)>100 or '@' not in email or len(email)>254 or category not in category_options():
  flash('Enter a valid worker name, email, and category.')
  return redirect(url_for('home'))
 try:
  c=db()
  try:
   c.execute("INSERT INTO users(name,email,password,role,category) VALUES(?,?,?,'worker',?)",(name,email,generate_password_hash(password),category))
   c.commit()
  finally:
   c.close()
  flash('Worker account created.')
 except sqlite3.IntegrityError:flash('That email address is already registered.')
 return redirect(url_for('home'))

@app.route('/admin/categories',methods=['POST'])
def add_category():
 u=user()
 if not u or u['role']!='admin':
  return ('Forbidden',403)
 name=request.form.get('name','').strip()
 department=request.form.get('department','').strip()
 worker_category=request.form.get('worker_category','').strip() or name
 if not name or len(name)>60 or not department or len(department)>100 or len(worker_category)>60:
  flash('Provide a category name, department, and worker category within the allowed lengths.')
  return redirect(url_for('home'))
 c=db()
 try:
  c.execute('INSERT INTO departments(name) VALUES(?) ON CONFLICT(name) DO NOTHING',(department,))
  c.execute(
   'INSERT INTO complaint_categories(name,department,worker_category) VALUES(?,?,?)',
   (name,department,worker_category)
  )
  c.commit()
  flash('Complaint category added.')
 except sqlite3.IntegrityError:
  flash('That complaint category already exists.')
 finally:
  c.close()
 return redirect(url_for('home'))

@app.route('/admin/categories/<path:category>/department',methods=['POST'])
def update_category_department(category):
 u=user()
 if not u or u['role']!='admin':
  return ('Forbidden',403)
 department=request.form.get('department','').strip()
 if not department or len(department)>100:
  flash('Enter a department name of no more than 100 characters.')
  return redirect(url_for('home'))
 c=db()
 result=c.execute(
  'UPDATE complaint_categories SET department=? WHERE name=? AND active=1',
  (department,category)
 )
 if result.rowcount:
  c.execute('INSERT INTO departments(name) VALUES(?) ON CONFLICT(name) DO NOTHING',(department,))
  c.commit()
  flash('Category routing updated.')
 else:
  c.rollback()
  flash('Active category not found.')
 c.close()
 return redirect(url_for('home'))

@app.route('/admin/categories/<path:category>/retire',methods=['POST'])
def retire_category(category):
 u=user()
 if not u or u['role']!='admin':
  return ('Forbidden',403)
 if category=='Other':
  flash('The Other category cannot be retired.')
  return redirect(url_for('home'))
 c=db()
 usage=c.execute('SELECT COUNT(*) AS total FROM complaints WHERE category=?',(category,)).fetchone()['total']
 if usage:
  c.close()
  flash('This category is used by existing reports and cannot be retired.')
  return redirect(url_for('home'))
 result=c.execute(
  'UPDATE complaint_categories SET active=0 WHERE name=? AND active=1',
  (category,)
 )
 c.commit()
 c.close()
 flash('Category retired.' if result.rowcount else 'Active category not found.')
 return redirect(url_for('home'))

@app.route('/admin/citizens/<int:citizen_id>/toggle',methods=['POST'])
def toggle_citizen(citizen_id):
 u=user()
 if not u or u['role']!='admin':
  return ('Forbidden',403)
 c=db()
 citizen=c.execute(
  "SELECT id,active FROM users WHERE id=? AND role='citizen'",
  (citizen_id,)
 ).fetchone()
 if not citizen:
  c.close()
  return ('Not found',404)
 active=0 if citizen['active'] else 1
 c.execute('UPDATE users SET active=? WHERE id=?',(active,citizen_id))
 c.commit()
 c.close()
 flash('Citizen account '+('enabled.' if active else 'disabled.'))
 return redirect(url_for('home'))

@app.route('/admin/complaints/<int:cid>/assign',methods=['POST'])
def assign_complaint(cid):
 u=user()
 if not u or u['role']!='admin':return ('Forbidden',403)
 worker_id=request.form.get('worker_id','').strip()
 c=db()
 complaint=c.execute('SELECT * FROM complaints WHERE id=?',(cid,)).fetchone()
 if not complaint:
  c.close()
  return ('Not found',404)
 worker=None
 if worker_id:
  worker=c.execute("SELECT id,name FROM users WHERE id=? AND role='worker'",(worker_id,)).fetchone()
  if not worker:
   c.close()
   flash('Choose a valid department worker.')
   return redirect(url_for('detail',cid=cid))
 status='Assigned' if worker else 'Pending'
 c.execute('UPDATE complaints SET worker_id=?,status=? WHERE id=?',(worker['id'] if worker else None,status,cid))
 record_history(c,cid,u['id'],'assigned',('Assigned to '+worker['name']+'.') if worker else 'Complaint unassigned.',status)
 c.commit();c.close()
 if worker:notify(worker['id'],cid,'Complaint '+complaint_reference(cid)+' assigned to you.','assignment',url_for('detail',cid=cid))
 notify(complaint['citizen_id'],cid,'Complaint '+complaint_reference(cid)+' assignment was updated.','assignment',url_for('detail',cid=cid))
 flash('Complaint assignment updated.')
 return redirect(url_for('detail',cid=cid))

@app.route('/staff/complaints/<int:cid>/status',methods=['POST'])
def update_staff_status(cid):
 u=user()
 if not u or u['role'] not in ('admin','worker'):return ('Forbidden',403)
 status=request.form.get('status','').strip()
 allowed={'Pending','Assigned','In Progress','Reopened'}
 if status not in allowed:
  flash('Use the evidence form to submit completed work for citizen review.')
  return redirect(url_for('detail',cid=cid))
 c=db()
 complaint=c.execute('SELECT * FROM complaints WHERE id=?',(cid,)).fetchone()
 if not complaint:
  c.close()
  return ('Not found',404)
 if u['role']=='worker' and complaint['worker_id']!=u['id']:
  c.close()
  return ('Forbidden',403)
 if complaint['status'] in ('Closed','Resolved - Awaiting Citizen'):
  c.close()
  flash('This complaint is awaiting citizen review or already closed.')
  return redirect(url_for('detail',cid=cid))
 remarks=request.form.get('remarks','').strip()
 c.execute('UPDATE complaints SET status=?,resolution_remarks=? WHERE id=?',(status,remarks,cid))
 record_history(c,cid,u['id'],'status_updated',remarks,status)
 c.commit();c.close()
 notify(complaint['citizen_id'],cid,'Complaint '+complaint_reference(cid)+' status: '+status+'.','status',url_for('detail',cid=cid))
 flash('Complaint status updated.')
 return redirect(url_for('detail',cid=cid))

@app.route('/admin/workers/<int:wid>/delete',methods=['POST'])
def delete_worker(wid):
 u=user()
 if not u or u['role']!='admin':return ('Forbidden',403)
 c=db()
 assigned=c.execute("SELECT COUNT(*) n FROM complaints WHERE worker_id=? AND status NOT IN ('Closed','Resolved - Awaiting Citizen')",(wid,)).fetchone()['n']
 if assigned: c.close();flash('Cannot remove this worker while they have active assigned complaints.');return redirect(url_for('home'))
 community_activity=c.execute(
  'SELECT (SELECT COUNT(*) FROM community_posts WHERE author_id=?) + '
  '(SELECT COUNT(*) FROM community_comments WHERE user_id=?) + '
  '(SELECT COUNT(*) FROM community_likes WHERE user_id=?) AS total',
  (wid,wid,wid)
 ).fetchone()['total']
 if community_activity:
  c.close()
  flash('This worker has community activity. Keep the account so post and comment authorship remains intact.')
  return redirect(url_for('home'))
 c.execute("DELETE FROM notifications WHERE user_id=?",(wid,));c.execute("DELETE FROM users WHERE id=? AND role='worker'",(wid,));c.commit();c.close();flash('Worker account removed.');return redirect(url_for('home'))

@app.route('/admin/duplicates/<int:cid>/remove',methods=['POST'])
def remove_duplicate_link(cid):
 u=user()
 if not u or u['role']!='admin':return ('Forbidden',403)
 c=db();c.execute('UPDATE complaints SET duplicate_of=NULL WHERE id=?',(cid,));c.commit();c.close();flash('Duplicate link removed. Original complaint record retained.');return redirect(url_for('home'))

@app.route('/admin/reminders',methods=['POST'])
def reminders():
 u=user()
 if not u or u['role']!='admin':return ('Forbidden',403)
 c=db(); rows=c.execute("SELECT * FROM complaints WHERE status NOT IN ('Closed','Resolved - Awaiting Citizen') AND deadline<?",(datetime.now().isoformat(timespec='minutes'),)).fetchall()
 for r in rows:
  notify(r['worker_id'],r['id'],f'OVERDUE reminder: complaint #{r["id"]} requires action.') if r['worker_id'] else None
  notify(r['citizen_id'],r['id'],f'Complaint #{r["id"]} is overdue. Follow-up is in progress.')
 c.close();flash(f'Reminders sent for {len(rows)} overdue complaints.');return redirect(url_for('home'))

@app.route('/admin/reports.csv')
def admin_reports():
 u=user()
 if not u or u['role']!='admin':
  return ('Forbidden',403)
 c=db()
 rows=c.execute(
  "SELECT category,department,COUNT(*) AS total,"
  "SUM(CASE WHEN status='Pending' THEN 1 ELSE 0 END) AS pending,"
  "SUM(CASE WHEN status='Assigned' THEN 1 ELSE 0 END) AS assigned,"
  "SUM(CASE WHEN status IN ('In Progress','Reopened') THEN 1 ELSE 0 END) AS in_progress,"
  "SUM(CASE WHEN status IN ('Resolved - Awaiting Citizen','Closed') THEN 1 ELSE 0 END) AS resolved "
  'FROM complaints GROUP BY category,department ORDER BY category'
 ).fetchall()
 c.close()
 output=io.StringIO()
 writer=csv.writer(output)
 writer.writerow(['Category','Department','Total','Pending','Assigned','In progress','Resolved'])
 for row in rows:
  writer.writerow([row['category'],row['department'],row['total'],row['pending'],row['assigned'],row['in_progress'],row['resolved']])
 response=make_response(output.getvalue())
 response.headers['Content-Type']='text/csv; charset=utf-8'
 response.headers['Content-Disposition']='attachment; filename=civic-fix-report.csv'
 return response

@app.route('/community/posts/<int:post_id>/remove',methods=['POST'])
def remove_community_post(post_id):
 u=user()
 if not u or u['role']!='admin':
  return ('Forbidden',403)
 c=db()
 post=c.execute(
  'SELECT before_img,after_img FROM community_posts WHERE id=?',
  (post_id,)
 ).fetchone()
 if not post:
  c.close()
  return ('Not found',404)
 c.execute('DELETE FROM community_comments WHERE post_id=?',(post_id,))
 c.execute('DELETE FROM community_likes WHERE post_id=?',(post_id,))
 c.execute('DELETE FROM community_posts WHERE id=?',(post_id,))
 c.commit()
 c.close()
 for image in (post['before_img'],post['after_img']):
  if image:
   path=os.path.join(UPLOAD,image)
   if os.path.basename(image)==image and os.path.isfile(path):
    os.remove(path)
 flash('Community post removed.')
 return redirect(url_for('community'))

@app.route('/uploads/<path:name>')
def uploads(name):
 u=user()
 if not u:return redirect(url_for('login'))
 c=db()
 complaint=c.execute(
  'SELECT citizen_id,worker_id FROM complaints WHERE citizen_img=? OR before_img=? OR after_img=? LIMIT 1',
  (name,name,name)
 ).fetchone()
 post=c.execute(
  'SELECT id FROM community_posts WHERE before_img=? OR after_img=? LIMIT 1',
  (name,name)
 ).fetchone()
 c.close()
 if complaint:
  allowed=(
   u['role']=='admin'
   or u['role']=='citizen' and complaint['citizen_id']==u['id']
   or u['role']=='worker' and complaint['worker_id']==u['id']
  )
  if not allowed:return ('Forbidden',403)
 elif post:
  if u['role'] not in ('citizen','worker','admin'):return ('Forbidden',403)
 else:
  return ('Not found',404)
 response=send_from_directory(UPLOAD,name)
 response.headers['Cache-Control']='private, no-store'
 return response

@app.route('/service-worker.js')
def service_worker():
 response=send_from_directory(os.path.join(BASE,'static'),'service-worker.js')
 response.headers['Service-Worker-Allowed']='/'
 return response

if __name__=='__main__':
 init(); app.run(host='127.0.0.1',port=5000,debug=True)
