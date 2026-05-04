from flask import request, jsonify, url_for, render_template
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required, current_user
from itsdangerous import URLSafeTimedSerializer, SignatureExpired
from models import db, Admin, Opportunity
from app import app

# --- MAIN ROUTE ---

@app.route('/')
def index():
    return render_template('admin.html')


# --- AUTHENTICATION ROUTES ---

@app.route('/api/signup', methods=['POST'])
def signup():
    data = request.get_json()
    full_name = data.get('full_name')
    email = data.get('email')
    password = data.get('password')
    confirm_password = data.get('confirm_password')

    if not all([full_name, email, password, confirm_password]):
        return jsonify({"error": "All fields are required"}), 400
    if len(password) < 8:
        return jsonify({"error": "Password must be at least 8 characters"}), 400
    if password != confirm_password:
        return jsonify({"error": "Passwords do not match"}), 400
    if Admin.query.filter_by(email=email).first():
        return jsonify({"error": "Email already registered"}), 400

    hashed_pw = generate_password_hash(password)
    new_admin = Admin(full_name=full_name, email=email, password_hash=hashed_pw)
    
    db.session.add(new_admin)
    db.session.commit()
    return jsonify({"message": "Account created successfully"}), 201

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    remember = data.get('remember', False)

    user = Admin.query.filter_by(email=email).first()

    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({"error": "Invalid email or password"}), 401

    login_user(user, remember=remember)
    return jsonify({"message": "Logged in successfully"}), 200
@app.route('/api/check_auth', methods=['GET'])
def check_auth():
    if current_user.is_authenticated:
        return jsonify({
            "logged_in": True, 
            "name": current_user.full_name, 
            "email": current_user.email
        }), 200
    return jsonify({"logged_in": False}), 200
    
@app.route('/api/forgot_password', methods=['POST'])
def forgot_password():
    data = request.get_json()
    email = data.get('email')

    if not email:
        return jsonify({"error": "Email is required"}), 400

    user = Admin.query.filter_by(email=email).first()
    if user:
        s = URLSafeTimedSerializer(app.config['SECRET_KEY'])
        token = s.dumps(email, salt='password-reset-salt')
        reset_link = url_for('reset_password', token=token, _external=True)
        print(f"\n--- PASSWORD RESET LINK for {email}: {reset_link} ---\n")

    # Always return success to prevent email enumeration attacks
    return jsonify({"message": "If that email exists, a reset link has been sent."}), 200
@app.route('/reset_password/<token>', methods=['GET', 'POST'])
def reset_password(token):
    s = URLSafeTimedSerializer(app.config['SECRET_KEY'])
    try:
        # Verify the token is valid and hasn't expired (1 hour / 3600 seconds)
        email = s.loads(token, salt='password-reset-salt', max_age=3600)
    except SignatureExpired:
        return jsonify({"error": "The reset link has expired."}), 400
    
    # Note: For this assignment, we are just verifying the token works.
    # In a full app, you would render a form here to let the user type a new password.
    return jsonify({"message": f"Token valid for {email}. Ready to reset password."}), 200
@app.route('/api/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return jsonify({"message": "Logged out successfully"}), 200


# --- OPPORTUNITY MANAGEMENT ROUTES ---

@app.route('/api/opportunities', methods=['GET'])
@login_required
def get_opportunities():
    user_ops = Opportunity.query.filter_by(admin_id=current_user.id).all()
    output = []
    for op in user_ops:
        output.append({
            'id': op.id, 
            'name': op.name, 
            'duration': op.duration, 
            'start_date': op.start_date, 
            'description': op.description, 
            'skills': op.skills, 
            'category': op.category, 
            'future_opportunities': op.future_opportunities, 
            'max_applicants': op.max_applicants
        })
    return jsonify({"opportunities": output}), 200

@app.route('/api/opportunities', methods=['POST'])
@login_required
def add_opportunity():
    data = request.get_json()
    
    required = ['name', 'duration', 'start_date', 'description', 'skills', 'category', 'max_applicants']
    if not all(field in data for field in required):
        return jsonify({"error": "Missing required fields"}), 400

    new_op = Opportunity(
        name=data['name'], 
        duration=data['duration'], 
        start_date=data['start_date'],
        description=data['description'], 
        skills=data['skills'], 
        category=data['category'],
        future_opportunities=data.get('future_opportunities', ''), 
        max_applicants=data['max_applicants'],
        admin_id=current_user.id
    )
    db.session.add(new_op)
    db.session.commit()
    return jsonify({"message": "Opportunity created successfully", "id": new_op.id}), 201

@app.route('/api/opportunities/<int:id>', methods=['DELETE'])
@login_required
def delete_opportunity(id):
    op = Opportunity.query.get_or_404(id)
    if op.admin_id != current_user.id:
        return jsonify({"error": "Unauthorized"}), 403
    db.session.delete(op)
    db.session.commit()
    return jsonify({"message": "Opportunity deleted"}), 200
@app.route('/api/opportunities/<int:id>', methods=['PUT'])
@login_required
def edit_opportunity(id):
    op = Opportunity.query.get_or_404(id)
    if op.admin_id != current_user.id:
        return jsonify({"error": "Unauthorized"}), 403

    data = request.get_json()
    op.name = data.get('name', op.name)
    op.duration = data.get('duration', op.duration)
    op.start_date = data.get('start_date', op.start_date)
    op.description = data.get('description', op.description)
    op.skills = data.get('skills', op.skills)
    op.category = data.get('category', op.category)
    op.future_opportunities = data.get('future_opportunities', op.future_opportunities)
    op.max_applicants = data.get('max_applicants', op.max_applicants)

    db.session.commit()
    return jsonify({"message": "Opportunity updated successfully"}), 200