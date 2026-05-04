import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'super-secret-qf-internship-key'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///qf_admin.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False