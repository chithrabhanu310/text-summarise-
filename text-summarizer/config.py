"""
Configuration settings for the Text Summarizer API
"""

import os

class Config:
    """Base configuration"""
    DEBUG = False
    TESTING = False
    CORS_HEADERS = 'Content-Type'
    
    # Summarization settings
    DEFAULT_MAX_LENGTH = 150
    DEFAULT_MIN_LENGTH = 50
    MIN_TEXT_LENGTH = 50
    
    # Model settings
    MODEL_NAME = "facebook/bart-large-cnn"
    
    # Server settings
    HOST = "0.0.0.0"
    PORT = 5000

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    ENV = "development"

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    ENV = "production"

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    ENV = "testing"

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

def get_config(env=None):
    """Get configuration object based on environment"""
    if env is None:
        env = os.getenv('FLASK_ENV', 'development')
    return config.get(env, config['default'])
