"""
config/prod_config.py

Production configuration for Aurora Insights.
"""

class Config:
    """Base configuration class."""
    DEBUG = False
    TESTING = False
    ENV = 'production'

class ProdConfig(Config):
    """Production specific configuration."""
    SECRET_KEY = 'your_secret_key_here'
    SQLALCHEMY_DATABASE_URI = 'postgresql://user:password@localhost/aurora_prod'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

config_class = ProdConfig