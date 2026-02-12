# config/dev_config.py

import os

class DevConfig:
    """Development configuration class."""
    
    DEBUG = True
    TESTING = False
    
    # Database settings
    SQLALCHEMY_DATABASE_URI = "sqlite:///dev_db.sqlite"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Application settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'you-will-never-guess'
    API_KEY = os.environ.get('API_KEY') or 'dev_api_key'
    
    # Logging settings
    LOG_LEVEL = 'DEBUG'