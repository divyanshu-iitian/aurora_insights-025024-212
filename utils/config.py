import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
if os.path.exists('.env'):
    load_dotenv()

class Config:
    """Base config with default settings"""
    
    ENV = 'development'  # Default environment
    DEBUG = False
    TESTING = False
    
    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///default.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # JWT Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'your_secret_key_here')
    
    # API Configuration
    API_HOST = os.getenv('API_HOST', '0.0.0.0')
    API_PORT = int(os.getenv('API_PORT', 5000))
    
    pass


class DevelopmentConfig(Config):
    """Development environment specific configuration"""
    
    ENV = 'development'
    DEBUG = True
    TESTING = False
    
    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.getenv('DEV_DATABASE_URL', 'sqlite:///dev.db')
    
    pass


class ProductionConfig(Config):
    """Production environment specific configuration"""
    
    ENV = 'production'
    DEBUG = False
    TESTING = False
    
    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.getenv('PROD_DATABASE_URL', 'mysql://user:password@localhost/prod_db')
    
    # JWT Configuration
    SECRET_KEY = os.getenv('PROD_SECRET_KEY', 'your_secret_key_here')
    
    pass


class TestConfig(Config):
    """Configuration for testing"""
    
    ENV = 'testing'
    DEBUG = False
    TESTING = True
    
    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.getenv('TEST_DATABASE_URL', 'sqlite:///test.db')
    
    pass


# Configuration dictionary mapping environment names to their respective config classes
config_dict = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestConfig,
}

# Function to get the appropriate config class based on the current environment
def config_by_name(env_name):
    return config_dict.get(env_name, config)