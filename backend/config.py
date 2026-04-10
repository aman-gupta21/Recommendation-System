import os
from datetime import timedelta

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # CORS Configuration
    CORS_HEADERS = 'Content-Type'
    
    # JWT Configuration
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET', 'jwt-secret-key')
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(days=30)
    
    # Google Shopping API
    GOOGLE_SHOPPING_API_KEY = os.environ.get('GOOGLE_SHOPPING_API_KEY', '')
    GOOGLE_MERCHANT_ID = os.environ.get('GOOGLE_MERCHANT_ID', '')
    
    # Database
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///recommendation_system.db')
    
    # Recommendation Engine Settings
    COLLABORATIVE_WEIGHT = 0.5
    CONTENT_WEIGHT = 0.5
    MIN_RECOMMENDATIONS = 5
    MAX_RECOMMENDATIONS = 20
    SIMILARITY_THRESHOLD = 0.1

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False

class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
