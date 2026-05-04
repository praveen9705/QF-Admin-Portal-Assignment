

# Qatar Foundation Admin Portal - Backend Internship Assignment

This project is a secure, functional backend built with **Python** and **Flask** to support the existing Admin Portal UI. It implements user authentication and a complete CRUD system for Opportunities, dynamically managing content without page refreshes.

## 🛠️ Tech Stack
- **Backend:** Python 3.x, Flask
- **Database:** SQLite (via Flask-SQLAlchemy)
- **Authentication:** Flask-Login, Werkzeug (Password Hashing)
- **Frontend Integration:** Vanilla JS (Fetch API), JSON responses

## ✨ Features Implemented

### Phase 1: Authentication (Day 1)
- **US-1.1 Admin Sign Up:** Secure registration with password hashing, email validation, and duplicate email prevention.
- **US-1.2 Admin Login:** Session management using Flask-Login with "Remember Me" functionality. Generic error messages to prevent email enumeration.
- **US-1.3 Forgot Password:** Secure 1-hour expiry token generation using `itsdangerous`. Reset link logged to the console for testing.

### Phase 2: Opportunity Management (Day 2)
- **US-2.1 View All Opportunities:** Fetches and displays opportunities specific to the logged-in admin from the database.
- **US-2.2 Add a New Opportunity:** Modal form submission via JSON API, saving to the database with the admin's foreign key.
- **US-2.4 View Opportunity Details:** Dynamic modal populated via JSON data.
- **US-2.5 Edit an Opportunity:** Pre-filled form modal, updates database via PUT request, instant UI update.
- **US-2.6 Delete an Opportunity:** Secure deletion with ownership verification, instant UI update.

## 🚀 How to Run This Project Locally

Follow these steps to set up and run the application on your local machine:

**1. Clone the repository**
```bash
git clone https://github.com/praveen9705/QF-Admin-Portal-Assignment.git
cd QF-Admin-Portal-Assignment
```

**2. Create and activate a virtual environment**
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the application**
```bash
python app.py
```

**5. Access the portal**
Open your web browser and navigate to: `http://127.0.0.1:5000`

*(Note: The SQLite database will be automatically created in the project folder upon the first run.)*

## 📂 Project Structure
```
QF-Admin-Portal-Assignment/
│
├── app.py                 # Main application initialization
├── config.py              # Configuration settings (DB URI, Secret Keys)
├── models.py              # Database models (Admin, Opportunity)
├── routes.py              # Application endpoints/URLs for Auth and CRUD
├── requirements.txt       # List of Python dependencies
├── .gitignore             # Files ignored by Git (venv, db, etc.)
│
├── static/                # Provided UI (CSS, JS)
│   ├── admin.css
│   └── admin.js
│
└── templates/             # Provided UI (HTML)
    └── admin.html
```
```

### Step 2: Commit and Push the README
Go to your VS Code terminal and run these commands to add this professional documentation to your GitHub:

```bash
git add README.md
git commit -m "Added professional README with setup instructions"
git push origin main
```

