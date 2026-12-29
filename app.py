from flask import Flask, request, redirect, render_template_string, session
from  flask_sqlalchemy import SQLAlchemy
from functools import wraps
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sufuk.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
app.secret_key = "sufuk-secret-change-this-12345"  # <--change this to a long random secret key 
ADMIN_PASSWORD = "SUFUK2026"  # <--change this to a strong password

db = SQLAlchemy()
db.init_app(app)

class Client(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(200), default="")
    native_of = db.Column(db.String(100), default="")
    state_origin = db.Column(db.String(100), default="")
    lga_origin = db.Column(db.String(100), default="")
    survey_type = db.Column(db.String(100), default="")
    road = db.Column(db.String(200), default="")
    town = db.Column(db.String(100), default="")
    lga_land = db.Column(db.String(100), default="")
    state_land = db.Column(db.String(100), default="")
    contact_address = db.Column(db.String(300), default="")
    phone = db.Column(db.String(50), default="")
    signature = db.Column(db.String(300), default="")
    passport = db.Column(db.String(300), default="")
    plan_image = db.Column(db.String(300), default="")
    #---ADMIN FIELD - Admin go fill
    coordinates = db.Column(db.Text, default="")
    plan_no = db.Column(db.String(50), default="")
    beacons_used = db.Column(db.String(20), default="")
    status = db.Column(db.String(50), default="pending")

with app.app_context():
    db.create_all()

#-------------SECURE ADMIN - LOGIN CHECK---------
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('is_admin'):
            return redirect('/login')
        return f(*args, **kwargs)
    return decorated

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        if request.form.get('password') == ADMIN_PASSWORD:
            session['is_admin'] = True
            return redirect('/admin')
        return "<h3>Wrong password</h3><a href='/login'>Try again</a>"
    return """
    <div style="max-width:400px;margin:80px auto;font-family:Arial;text-align:center;">
        <h2>SUFUK Admin Login</h2>
        <form method="POST">
            <input type="password" name="password" placeholder="Enter Admin Password" style="width:100%;padding:12px;" required><br><br>
            <button style="padding:12px 20px;background:#0b6e4f;color:white;border:none;cursor:pointer;">Login</button>
        </form>
        <br><a href="/">Back Home</a>
    </div>
    """   

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')


# HTML IS INSIDE PYTHON HERE - No separate file

@app.route('/')
def home():
    return render_template_string("""
    <div style="max-width:800px;margin:auto;font-family:Arial;padding:20px;padding-bottom:120px;text-aling:center;">
        <h1>SUFUK GLOBAL VENTURES</h1>
        <p>RC: 2607470 | No. 35 Udoesen Uko Street, Off Oron Road, Uyo, Akwa Ibom</p>
        <p.080-2834-0201 | 081-6459-2219 | udemeukpong23@yahoo.com</p>
        <p>Engineering Services, Consultancy Services & Land Survey</p>
        <p>Welcome to SUFUK GLOBAL VENTURES - where quality meets precision.</p>
        <hr>
        <h2> Services; Consultancy Services & Land Survey</p>
        <hr>
        <h2>Our Services</h2>
        <ul>
        <li>Topographic Survey</li>
        <li>Cadastral Survey</li>
        <li>Engineering Survey</li>
        <li>Route Survey</li>
        <li>Hydro Survey</li>
        </ul>
        <br>
        <a href="login" style="color:#0b6e4f;font-weight:bold;">Admin - View Clients</a>
       
        <!--FILL ATOS -DOWN RIGHT-->
        <a href="/atos" style="position:fixed;bottom:20px;right:20px;backgroung:white;color:black;padding:16px 32px;border-radius:50px;text-decoration:none;font-weight:900;font-size:20px;border:3px solid black;box-shadow:0 4px 12px rgba(0,0,0,0.3);z-index:999;">AToS</a>
        

     <!--Whatsapp Button-->
     <a href="https://wa.me/2348028340201?text=Hello%20SUFUK%20SUFUK" target="_blank" style="position:fixed;bottom:20px;left:20px;background:#25D366;color:white;padding:16px 20px;border-radius:50px;text-decoration:none;font-weight:bold;font-size:16px;box-shadow:0 4px 12px rgba(0,0,0,0.3);z-index:999;">WhatsApp Us</a>
    </div>
    """)

#-------AtoS - CLIENT SIDE----
@app.route('/atos', methods=['GET','POST'])
def atos():
    if request.method=='POST':
        f = request.files.get('passport')
        fname = ""
        if f and f.filename:
            fname = f"passport_{request.form.get('phone')}_{f.filename}"
            f.save(os.path.join(app.config['UPLOAD_FOLDER'], fname))
        count = Client.query.count() + 1
        plan = f"SUFUK/2026/{count:03d}"
        c = Client(
                full_name =request.form.get('full_name'),
                native_of =request.form.get('native_of'),
                state_origin =request.form.get('state_origin'), 
                lga_origin =request.form.get('lga_origin'), 
                survey_type =request.form.get('survey_type'), 
                road =request.form.get('road'),
                town =request.form.get('town'),
                lga_land =request.form.get('lga-land'),
                state_land =request.form.get('state_land'),
                contact_address =request.form.get('contact_address'), 
                phone =request.form.get('phone'), 
                signature =request.form.get('signature'), 
                passport =fname,                
                plan_no = plan 
        )
        db.session().add(c)
        db.session().commit()
        return f"<h2>Thank You {c.full_name}!</h2><p>Your AtoS Recieved. Your Plane No is <b>{plan}</b>. we will contact you on {c.phone}.</p><a href='/'>Back Home</a>"
    return render_template_string("""
    <h2>AUTHORITY TO SURVEY (AtoS)</h2>
    <p>SUFUK GLOBAL VENTURES - RC: 2607470</p>
    <form method="POST" enctype="multipart/form-data">
      <p>I <input name="full_name" palceholder="Full Name" required style="width:80%">,</p>
      <p>A native of <input name="native_of" placeholder="Native Of"> do hereby authorize SUFUK to survey my land.</p>
      <h3>LOCATION OF LAND</h3>
      Survey Type: <select name="survey_type">
        <option>Cadastral Survey</option>
        <option>Topographic Survey</option>
        <option>Engineering Survey</option>
        <option>Route Survey</option>
        </select>
      Road/Street: <input name="road" required><br><br>
      Town/village: <input name="town" required><br><br>
      LGA: <input name="lga_land"><br><br>
      State: <input name="state_land"><br><br>
      Contact Address: <input name="contact_address" style="width:80%"><br><br>
      phone (Mandatory): <input name="phone" required><br><br>
      <b>AFFIX PASSPORT:</b> <input type="file" name="passport" accept="image/*"><br><br>
      Signature (Type Full Name): <input name="signature" required><br><br>
      <button type="submit" style="padding:12px 20px;background:green;color:white;"Submit AtoS</button>
      </form>
      """)    

@app.route('/admin')
def admin():
    search = request.args.get('q', '')
    if search:
        clients = Client.query.filter(Client.full_name.contains(search) | Client.phone.contains(search) | Client.plan_no.contains(search)).all()
    else:
        clients = Client.query.all()
    rows =""
    for c in clients:
        rows += f'''
        <div style="border:1px solid #ccc;padding:12px;margin-buttom:8px;"><b>{c.full_name}</b> - {c.phone} | {c.survey_type}<br>
           Land: {c.road}, {c.town} | plan: <b>{c.plan_no}</b> | Beacons:{c.beacons_used} | Status: {c.status}<br>
           <a href="/client/{c.id}">View - Add Coordinates&plan</a>      
        </div> 
        '''
    return f"""
    <h2>SUFUK Admin - All Clients ({len(clients)})</h2>
    <form><input name="q" placeholder="Search name / phone / plan no" value="{search}"> <button>Search</button></form>
    <hr>{rows}<br><a href='/'>Back Home</a>
    """
 
@app.route('/admin/delete/<int:id>')
def admin_delete_client(id):
    c = Client.query.get_or_404(id)
    # Delete plan image file too
    db.session.delete(c)
    db.session.commit()
    return redirect('/admin')

@app.route('/client/<int:id>', methods=['GET','POST'])
def client_detail(id):
    c = Client.query.get_or_404(id)
    if request.method=='POST':
        f = request.files.get('plan_image')
        if f and f.filename:
            fname = f"plan_{c.id}_{f.filename}"
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            f.save(os.path.join(app.config['UPLOAD_FOLDER'], fname))
            c.plan_image = fname
        c.coordinate = request.form.get('coordinates')
        c.plan_no = request.form.get('plan_no')
        c.beacons_used = request.form.get('beacons_used')
        c.status = request.form.get('status')
        db.session().commit()
        return redirect(f'/client/{id}')
    img = f'<br><img src="/static/uploads/{c.passport}" width="150">' if c.passport else "<br>NO Passport"
    plan_img = f'<br><img src="/static/uploads/{c.plan_image}" width="300">' if c.plan_image else "<br>No Plan Image Yet"
    return f"""
    <h2>CLIENT FILE: {c.full_name} - {c.plan_no}</h2>
    <h3>---AtoS Data (From Client) ---</h3>
    <p><b>Survey Type:</b> {c.survey_type}</p>
    <p><b>Land: {c.road}, {c.town}, {c.lga_land}, {c.state_land}</p>
    <p><b>Address: {c.contact_address} \ <b>Phone:</b> {c.phone} | <b>Signature:</b> {c.signature}</p>
    <p><b>Passport:</b> {img}</p>
    <h3>Survey Plan:</h3>
    {plan_img}
    <hr>
    <h3>---Surveyor - Add Coordinates & plan Details ---</h3>C
    <form method="POST" enctype="multipart/form-data">
      plan No: <input name="plan_no" value="{c.plan_no}" style="width:200px"><br><br>
      Beacon Used: <input name="beacons_used" value="{c.beacons_used}" placeholder="e.g. 4"><br><br>
      Status: <select name="status">
        <option>{c.status}</option><option>Pending</option><option>Surveyed</option><option>Plan Ready</option><option>Delivered</option></select><br><br>
      <b>Coordinates (One beacon per line):</b><br>
      <textarea name="coordinates" rows="8" cols="60" placeholder="Beacon 1:N 374532, E 557643.267&#10;Beacon 2: N 374533, E 557644">{c.coordinates}</textarea><br><br>
      <button style="padding:12px 20px;background:blue;color:white;">Save Survey Details</button>
      <b>Upload Survey Plan Image:</b><br>
      <input type="file" name="plan_image" accept=image/*,.pdf"><br><br>
      </form>
      <br><a href="/admin">Back to All Clients</a> | <a href="/logout">Logout</a>
      """

if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)