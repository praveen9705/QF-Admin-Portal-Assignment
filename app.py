from flask import Flask, redirect, url_for, request, jsonify # Make sure these are imported!
from flask_login import LoginManager
from config import Config
from models import db, Admin

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return Admin.query.get(int(user_id))

# ADD THIS NEW FUNCTION HERE:
@login_manager.unauthorized_handler
def unauthorized():
    # If the request expects JSON (like our fetch calls), return a JSON 401 error
    if request.accept_mimetypes.best_match(['application/json', 'text/html']) == 'application/json':
        return jsonify({"error": "Authentication required"}), 401
    # Otherwise, redirect to the login page
    return redirect(url_for('index'))

# Import routes after app is created
from routes import *

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)