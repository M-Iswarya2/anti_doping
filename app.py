from flask import Flask , render_template, request, redirect, session, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///doping1.db'

app.secret_key ='doping'  # replace with your own secret key!

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fullname = db.Column(db.String(255),nullable=False)
    username = db.Column(db.String(255),unique=True,nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def is_correct_password(self,password):
        return check_password_hash(self.password, password)

@app.route('/register.html', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        fullname = request.form.get('fullname')
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm = request.form.get('confirm')
        phone = request.form.get('phone')
        
        if password!= confirm:
            return 'Passwords do not match'
        
        user = User.query.filter_by(username=username).first()
        if user:
            return 'Username already exists'
        
        new_user = User(fullname=fullname, username=username, email=email, password=password)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('start'))
    
    return render_template('register.html')

@app.route('/view.html')
def view():
    return render_template('view.html')

@app.route('/feedback.html')
def feedback():
    return render_template('feedback.html')

@app.route('/leaderboard.html')
def leaderboard():
    return render_template('leaderboard.html')

@app.route('/quizzes.html')
def quizzes():
    return render_template('quizzes.html')

@app.route('/studyvids.html')
def studyvids():
    return render_template('studyvids.html')

@app.route('/friendschat.html')
def friendschat():
    return render_template('friendschat.html')

@app.route('/start.html')
def start():
    return render_template('start.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email).first()
        
        if user and user.is_correct_password(password):            
            session['user_id'] = user.id
            return redirect(url_for('view'))
        else:
            return 'Invalid credentials'
    
    return render_template('start.html')


@app.route('/')
def home():
    return render_template('first.html')

if (__name__) =='__main__':
    with app.app_context():
        db.create_all()
        app.run(debug=True)