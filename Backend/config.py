"""
Backend Configuration Module
Manages application configuration and settings.
"""

import os
from decimal import Decimal
from datetime import timedelta


class BaseConfig:
    """Base configuration with default settings."""
    
    # Application Info
    APP_NAME = "Stock Tracker Pro"
    APP_VERSION = "2.0.0"
    APP_AUTHOR = "Stock Tracker Team"
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-please-change-in-production')
    DEBUG = False
    TESTING = False
    
    # Server Configuration
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))
    
    # Request Configuration
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max request size
    JSON_SORT_KEYS = False
    JSONIFY_PRETTYPRINT_REGULAR = True
    
    # Session Configuration
    SESSION_COOKIE_NAME = 'stock_tracker_session'
    SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    PERMANENT_SESSION_LIFETIME = timedelta(hours=1)
    
    # Application Limits
    MAX_ENTRIES_PER_CALCULATION = 50
    MAX_QUANTITY = Decimal('1000000')
    MIN_QUANTITY = Decimal('0.0001')
    
    # Validation Settings
    SYMBOL_MIN_LENGTH = 1
    SYMBOL_MAX_LENGTH = 5
    ALLOWED_SEPARATORS = [',', ' ', ';', '|', '\n']
    
    # API Configuration
    API_RATE_LIMIT = 100  # requests per hour per IP
    API_RATE_LIMIT_STORAGE = 'memory'
    ENABLE_API = True
    API_CORS_ORIGINS = ['*']  # Restrict in production
    
    # Export Configuration
    ENABLE_EXPORT_TXT = True
    ENABLE_EXPORT_CSV = True
    ENABLE_EXPORT_JSON = True
    ENABLE_EXPORT_HTML = True
    MAX_EXPORT_SIZE = 10 * 1024 * 1024  # 10MB
    
    # Feature Flags
    ENABLE_CHARTS = True
    ENABLE_REAL_TIME_VALIDATION = True
    ENABLE_SEARCH = True
    ENABLE_SECTOR_FILTER = True
    ENABLE_QUICK_ADD = True
    ENABLE_LOCAL_STORAGE = True
    ENABLE_SAMPLE_DATA = True
    
    # Logging Configuration
    LOG_LEVEL = 'INFO'
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    LOG_FILE = 'stock_tracker.log'
    LOG_MAX_BYTES = 10 * 1024 * 1024  # 10MB
    LOG_BACKUP_COUNT = 5
    
    # Cache Configuration
    CACHE_TYPE = 'simple'
    CACHE_DEFAULT_TIMEOUT = 300  # 5 minutes
    
    # Stock Data Configuration
    DEFAULT_CURRENCY = 'USD'
    PRICE_DECIMAL_PLACES = 2
    QUANTITY_DECIMAL_PLACES = 4
    VALUE_DECIMAL_PLACES = 2
    
    # UI Configuration
    ITEMS_PER_PAGE = 25
    SEARCH_MIN_CHARS = 1
    ANIMATION_DURATION = 300  # milliseconds
    
    # Error Messages
    ERROR_MESSAGES = {
        'empty_input': 'Please enter at least one stock with quantity.',
        'invalid_format': 'Invalid format. Use: SYMBOL:QUANTITY (e.g., AAPL:10)',
        'symbol_not_found': 'Stock symbol "{symbol}" not found in database.',
        'invalid_quantity': 'Quantity must be a positive number.',
        'duplicate_symbol': 'Duplicate symbol "{symbol}" found.',
        'max_entries_exceeded': 'Maximum {max} entries allowed.',
        'quantity_too_small': 'Quantity must be at least {min}.',
        'quantity_too_large': 'Quantity cannot exceed {max}.',
        'calculation_error': 'An error occurred during calculation.',
        'export_error': 'Failed to export report.',
    }
    
    # Success Messages
    SUCCESS_MESSAGES = {
        'calculation_complete': 'Portfolio calculated successfully!',
        'export_complete': 'Report exported successfully!',
        'validation_passed': 'Input validated successfully.',
    }


class DevelopmentConfig(BaseConfig):
    """Development environment configuration."""
    
    DEBUG = True
    TESTING = False
    
    # Development Server
    HOST = '127.0.0.1'
    PORT = 5000
    
    # Logging
    LOG_LEVEL = 'DEBUG'
    
    # More lenient limits for testing
    API_RATE_LIMIT = 1000
    
    # Enable all features in development
    ENABLE_API = True
    ENABLE_CHARTS = True
    ENABLE_REAL_TIME_VALIDATION = True


class ProductionConfig(BaseConfig):
    """Production environment configuration."""
    
    DEBUG = False
    TESTING = False
    
    # Security: Must use environment variable in production
    SECRET_KEY = os.getenv('SECRET_KEY')
    
    if not SECRET_KEY:
        raise ValueError("SECRET_KEY environment variable must be set in production!")
    
    # Production Server
    HOST = '0.0.0.0'
    PORT = int(os.getenv('PORT', 8000))
    
    # Secure Session
    SESSION_COOKIE_SECURE = True  # Requires HTTPS
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Strict'
    
    # Logging
    LOG_LEVEL = 'WARNING'
    
    # Stricter rate limiting
    API_RATE_LIMIT = 50
    
    # CORS - Restrict origins in production
    API_CORS_ORIGINS = os.getenv('CORS_ORIGINS', '').split(',')
    
    # Cache
    CACHE_TYPE = 'redis'  # Use Redis in production
    CACHE_REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')


class TestingConfig(BaseConfig):
    """Testing environment configuration."""
    
    DEBUG = True
    TESTING = True
    
    # Disable CSRF for testing
    WTF_CSRF_ENABLED = False
    
    # Faster testing
    SESSION_COOKIE_SECURE = False
    
    # Logging
    LOG_LEVEL = 'DEBUG'
    
    # No rate limiting in tests
    API_RATE_LIMIT = float('inf')
    
    # Test-specific settings
    MAX_ENTRIES_PER_CALCULATION = 10  # Lower for faster tests
    CACHE_TYPE = 'null'  # No caching in tests


class StagingConfig(ProductionConfig):
    """Staging environment configuration (pre-production)."""
    
    DEBUG = False
    TESTING = False
    
    # Logging
    LOG_LEVEL = 'INFO'
    
    # Less strict rate limiting than production
    API_RATE_LIMIT = 100


# Configuration dictionary mapping
config_map = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'staging': StagingConfig,
    'default': DevelopmentConfig
}


def get_config(env_name=None):
    """
    Get configuration object based on environment name.
    
    Args:
        env_name: Environment name (development, production, testing, staging)
                 If None, reads from FLASK_ENV environment variable
    
    Returns:
        Configuration class instance
    
    Example:
        >>> config = get_config('production')
        >>> print(config.DEBUG)
        False
    """
    if env_name is None:
        env_name = os.getenv('FLASK_ENV', 'development')
    
    config_class = config_map.get(env_name, config_map['default'])
    return config_class()


def validate_config(config_obj):
    """
    Validate configuration object to ensure all required settings are present.
    
    Args:
        config_obj: Configuration object to validate
    
    Raises:
        ValueError: If required configuration is missing or invalid
    
    Returns:
        bool: True if configuration is valid
    """
    required_attrs = [
        'SECRET_KEY', 'HOST', 'PORT', 'MAX_CONTENT_LENGTH',
        'MAX_ENTRIES_PER_CALCULATION', 'MAX_QUANTITY', 'MIN_QUANTITY'
    ]
    
    for attr in required_attrs:
        if not hasattr(config_obj, attr):
            raise ValueError(f"Missing required configuration: {attr}")
        
        value = getattr(config_obj, attr)
        if value is None:
            raise ValueError(f"Configuration {attr} cannot be None")
    
    # Validate numeric values
    if config_obj.PORT < 1 or config_obj.PORT > 65535:
        raise ValueError(f"Invalid PORT: {config_obj.PORT}. Must be between 1-65535")
    
    if config_obj.MAX_QUANTITY <= config_obj.MIN_QUANTITY:
        raise ValueError("MAX_QUANTITY must be greater than MIN_QUANTITY")
    
    if config_obj.MAX_ENTRIES_PER_CALCULATION < 1:
        raise ValueError("MAX_ENTRIES_PER_CALCULATION must be at least 1")
    
    return True


# Export configuration getter
__all__ = ['get_config', 'validate_config', 'BaseConfig', 
           'DevelopmentConfig', 'ProductionConfig', 'TestingConfig']