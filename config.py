import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'super-secret-key-women-safety'
    DATABASE_URI = 'database/database.db'
    DEBUG = True