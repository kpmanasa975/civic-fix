from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, send_from_directory
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import sqlite3, os, json, uuid, base64, urllib.request, urllib.error, re
from datetime import datetime, timedelta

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
CATEGORIES=['Sewage','Street Light','Water Leakage','Road','Garbage','Other']

def db():
 os.makedirs(os.path.dirname(DB) or '.',exist_ok=True)
 c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; return c

def init():
 c=db(); q=c.cursor()
 q.executescript('''CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE, password TEXT, role TEXT, district TEXT, taluk TEXT, panchayat TEXT, village TEXT, category TEXT);
 CREATE TABLE IF NOT EXISTS complaints(id INTEGER PRIMARY KEY, citizen_id INTEGER, title TEXT, description TEXT, category TEXT, district TEXT, taluk TEXT, panchayat TEXT, village TEXT, address TEXT, status TEXT DEFAULT 'Pending', worker_id INTEGER, created TEXT, deadline TEXT, before_img TEXT, after_img TEXT, feedback TEXT, rating INTEGER, citizen_closed INTEGER DEFAULT 0, duplicate_of INTEGER, extension_status TEXT, extension_reason TEXT, extension_days INTEGER, extension_decided_by INTEGER, extension_decided_at TEXT);
 CREATE TABLE IF NOT EXISTS notifications(id INTEGER PRIMARY KEY, user_id INTEGER, complaint_id INTEGER, message TEXT, created TEXT, seen INTEGER DEFAULT 0);
 CREATE TABLE IF NOT EXISTS locations(id INTEGER PRIMARY KEY, district TEXT, taluk TEXT, panchayat TEXT, village TEXT);
 ''')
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

def notify(uid,cid,msg):
 c=db(); c.execute('INSERT INTO notifications(user_id,complaint_id,message,created) VALUES(?,?,?,?)',(uid,cid,msg,datetime.now().isoformat(timespec='minutes'))); c.commit(); c.close()

def current(): return session.get('uid')
def user():
 if not current(): return None
 c=db(); u=c.execute('SELECT * FROM users WHERE id=?',(current(),)).fetchone(); c.close(); return u

@app.route('/')
def home():
 u=user()
 if not u:return redirect(url_for('login'))
 c=db()
 baseq='SELECT c.*, w.name AS worker_name FROM complaints c LEFT JOIN users w ON w.id=c.worker_id'
 if u['role']=='citizen': rows=c.execute(baseq+' WHERE c.citizen_id=? ORDER BY c.id DESC',(u['id'],)).fetchall()
 elif u['role']=='worker': rows=c.execute(baseq+' WHERE c.worker_id=? ORDER BY c.id DESC',(u['id'],)).fetchall()
 else: rows=c.execute(baseq+' ORDER BY c.id DESC').fetchall()
 notes=c.execute('SELECT * FROM notifications WHERE user_id=? ORDER BY id DESC LIMIT 8',(u['id'],)).fetchall()
 workers=c.execute("SELECT * FROM users WHERE role='worker' ORDER BY name").fetchall() if u['role']=='admin' else []
 dups=c.execute('SELECT id,duplicate_of FROM complaints WHERE duplicate_of IS NOT NULL ORDER BY id DESC').fetchall() if u['role']=='admin' else []
 c.close()
 return render_template('dashboard.html',u=u,rows=rows,notes=notes,workers=workers,dups=dups)

@app.route('/register',methods=['GET','POST'])
def register():
 if request.method=='POST':
  f=request.form; c=db()
  try:
   c.execute('INSERT INTO users(name,email,password,role,district,taluk,panchayat,village) VALUES(?,?,?,?,?,?,?,?)',(f['name'],f['email'].lower(),generate_password_hash(f['password']),'citizen',f['district'],f['taluk'],f['panchayat'],f['village']))
   c.commit(); uid=c.execute('SELECT id FROM users WHERE email=?',(f['email'].lower(),)).fetchone()['id']; session['uid']=uid; flash('Account created successfully.'); return redirect(url_for('home'))
  except sqlite3.IntegrityError: flash('Email already registered.')
  finally:c.close()
 return render_template('auth.html',mode='register')

@app.route('/login',methods=['GET','POST'])
def login():
 if request.method=='POST':
  c=db(); u=c.execute('SELECT * FROM users WHERE email=?',(request.form['email'].lower(),)).fetchone(); c.close()
  if u and check_password_hash(u['password'],request.form['password']): session['uid']=u['id']; return redirect(url_for('home'))
  flash('Invalid email or password.')
 return render_template('auth.html',mode='login')
@app.route('/logout')
def logout():session.clear();return redirect(url_for('login'))

@app.route('/api/districts')
def districts(): return jsonify(sorted(LOCATION_DATA.keys()))
@app.route('/api/taluks/<district>')
def taluks(district): return jsonify(sorted(LOCATION_DATA.get(district,{}).keys()))
@app.route('/complaint',methods=['GET','POST'])
def complaint():
 u=user()
 if not u or u['role']!='citizen':return redirect(url_for('login'))
 if request.method=='POST':
  f=request.form; c=db(); cat=f['category']
  # Find same citizen/location/category open complaint as likely duplicate and link to it.
  dup=c.execute("SELECT id FROM complaints WHERE category=? AND district=? AND taluk=? AND panchayat=? AND village=? AND status!='Closed' AND id IN (SELECT id FROM complaints WHERE title LIKE ? OR description LIKE ?) ORDER BY id DESC LIMIT 1",(cat,f['district'],f['taluk'],f['panchayat'],f['village'],'%'+f['title'][:12]+'%','%'+f['title'][:12]+'%')).fetchone()
  worker=c.execute('SELECT * FROM users WHERE role=\'worker\' AND category=? ORDER BY id LIMIT 1',(cat,)).fetchone()
  if not worker: worker=c.execute("SELECT * FROM users WHERE role='admin' LIMIT 1").fetchone()
  deadline=(datetime.now()+timedelta(days=3)).isoformat(timespec='minutes')
  cur=c.execute('INSERT INTO complaints(citizen_id,title,description,category,district,taluk,panchayat,village,address,worker_id,created,deadline,duplicate_of) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',(u['id'],f['title'],f['description'],cat,f['district'],f['taluk'],f['panchayat'],f['village'],f.get('address',''),worker['id'] if worker else None,datetime.now().isoformat(timespec='minutes'),deadline,dup['id'] if dup else None)); cid=cur.lastrowid; c.commit(); c.close()
  if worker:notify(worker['id'],cid,f'New {cat} complaint #{cid} assigned in {f["village"]}.')
  flash('Complaint submitted and routed automatically.'+(f' Linked as a possible duplicate of #{dup["id"]}.' if dup else '')); return redirect(url_for('home'))
 return render_template('complaint.html',categories=CATEGORIES)

@app.route('/complaint/<int:cid>')
def detail(cid):
 u=user(); c=db(); r=c.execute('SELECT c.*,u.name citizen_name,w.name worker_name FROM complaints c LEFT JOIN users u ON u.id=c.citizen_id LEFT JOIN users w ON w.id=c.worker_id WHERE c.id=?',(cid,)).fetchone(); c.close()
 if not r:return ('Not found',404)
 if u['role']=='citizen' and r['citizen_id']!=u['id']:return ('Forbidden',403)
 if u['role']=='worker' and r['worker_id']!=u['id']:return ('Forbidden',403)
 return render_template('detail.html',u=u,r=r)

@app.route('/worker/<int:cid>/complete',methods=['POST'])
def complete(cid):
 u=user()
 if not u or u['role']!='worker':return ('Forbidden',403)
 f=request.form; before=request.files.get('before_img'); after=request.files.get('after_img')
 if not before or not before.filename or not after or not after.filename:flash('Upload both before and after photos.');return redirect(url_for('detail',cid=cid))
 if request.form.get('photo_confirm')!='yes':flash('Please confirm that the uploaded photos belong to this complaint.');return redirect(url_for('detail',cid=cid))
 allowed={'.jpg','.jpeg','.png','.webp'}
 if any(os.path.splitext(secure_filename(x.filename))[1].lower() not in allowed for x in (before,after)):flash('Only JPG, PNG and WEBP images are accepted.');return redirect(url_for('detail',cid=cid))
 c=db(); r=c.execute('SELECT * FROM complaints WHERE id=? AND worker_id=?',(cid,u['id'])).fetchone()
 if not r:c.close();return ('Forbidden',403)
 if r['status'] in ('Closed','Resolved - Awaiting Citizen'):c.close();flash('This complaint is already submitted for citizen verification.');return redirect(url_for('detail',cid=cid))
 after_bytes=after.read()
 passed,reason=verify_after_photo(after_bytes,secure_filename(after.filename),r)
 if not passed:c.close();flash(reason);return redirect(url_for('detail',cid=cid))
 before.seek(0)
 names=[]
 for file in (before,after):
  ext=os.path.splitext(secure_filename(file.filename))[1].lower(); name=f'{uuid.uuid4().hex}{ext}'; file.save(os.path.join(UPLOAD,name)); names.append(name)
 
 c.execute("UPDATE complaints SET before_img=?,after_img=?,status='Resolved - Awaiting Citizen',extension_status=NULL WHERE id=?",(names[0],names[1],cid)); c.commit(); citizen=r['citizen_id'];c.close();notify(citizen,cid,f'Complaint #{cid} marked resolved. Please review and close or reopen it.');flash('Work marked complete. Citizen verification is now required.');return redirect(url_for('home'))

@app.route('/complaint/<int:cid>/review',methods=['POST'])
def review(cid):
 u=user()
 if not u or u['role']!='citizen':return ('Forbidden',403)
 f=request.form;c=db();r=c.execute('SELECT * FROM complaints WHERE id=? AND citizen_id=?',(cid,u['id'])).fetchone()
 if not r:c.close();return ('Forbidden',403)
 if r['status']!='Resolved - Awaiting Citizen':c.close();flash('This complaint is not awaiting your review.');return redirect(url_for('detail',cid=cid))
 if f['decision']=='close':
  c.execute("UPDATE complaints SET status='Closed',citizen_closed=1,feedback=?,rating=? WHERE id=?",(f.get('feedback',''),int(f.get('rating',5)),cid));msg=f'Citizen confirmed and closed complaint #{cid}.'
 else:
  c.execute("UPDATE complaints SET status='Reopened',citizen_closed=0,feedback=?,rating=NULL WHERE id=?",(f.get('feedback',''),cid));msg=f'Citizen reopened complaint #{cid}; please rework.'
 worker=r['worker_id'];c.commit();c.close();
 if worker:notify(worker,cid,msg)
 flash('Your review has been saved.');return redirect(url_for('home'))

@app.route('/worker/<int:cid>/extension',methods=['POST'])
def extension(cid):
 u=user()
 if not u or u['role']!='worker':return ('Forbidden',403)
 f=request.form;c=db();r=c.execute('SELECT * FROM complaints WHERE id=? AND worker_id=?',(cid,u['id'])).fetchone()
 if not r:c.close();return ('Forbidden',403)
 if r['status'] in ('Resolved - Awaiting Citizen','Closed'):c.close();flash('Extension is unavailable after work completion.');return redirect(url_for('detail',cid=cid))
 if r['extension_status']=='Pending':c.close();flash('An extension request is already pending.');return redirect(url_for('detail',cid=cid))
 days=max(1,min(7,int(f.get('days',1))))
 c.execute("UPDATE complaints SET extension_status='Pending',extension_reason=?,extension_days=? WHERE id=?",(f['reason'],days,cid)); admins=[x['id'] for x in c.execute("SELECT id FROM users WHERE role='admin'").fetchall()];c.commit();c.close()
 for aid in admins:notify(aid,cid,f'Worker requested {days}-day deadline extension for complaint #{cid}.')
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
 if worker:notify(worker,cid,msg)
 flash('Extension decision saved.');return redirect(url_for('home'))


@app.route('/admin/workers',methods=['POST'])
def add_worker():
 u=user()
 if not u or u['role']!='admin':return ('Forbidden',403)
 f=request.form
 if f.get('password')!=f.get('confirm'):flash('Passwords do not match.');return redirect(url_for('home'))
 if len(f.get('password',''))<6:flash('Worker password must be at least 6 characters.');return redirect(url_for('home'))
 try:
  c=db();c.execute("INSERT INTO users(name,email,password,role,category) VALUES(?,?,?,'worker',?)",(f['name'].strip(),f['email'].lower().strip(),generate_password_hash(f['password']),f['category']));c.commit();c.close();flash('Worker account created.')
 except sqlite3.IntegrityError:flash('That email address is already registered.')
 return redirect(url_for('home'))

@app.route('/admin/workers/<int:wid>/delete',methods=['POST'])
def delete_worker(wid):
 u=user()
 if not u or u['role']!='admin':return ('Forbidden',403)
 c=db()
 assigned=c.execute("SELECT COUNT(*) n FROM complaints WHERE worker_id=? AND status NOT IN ('Closed','Resolved - Awaiting Citizen')",(wid,)).fetchone()['n']
 if assigned: c.close();flash('Cannot remove this worker while they have active assigned complaints.');return redirect(url_for('home'))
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

@app.route('/uploads/<path:name>')
def uploads(name):return send_from_directory(UPLOAD,name)

if __name__=='__main__':
 init(); app.run(host='127.0.0.1',port=5000,debug=True)
