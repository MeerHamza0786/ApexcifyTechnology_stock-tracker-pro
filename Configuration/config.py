"""
Configuration Module
Environment-based configuration for Stock Tracker Pro.
This file handles loading configuration from environment variables and .env files.
"""

import os
from pathlib import Path
from decimal import Decimal
from datetime import timedelta

# Try to load from .env file if it exists
try:
    from dotenv import load_dotenv
    
    # Find .env file
    env_path = Path('.') / '.env'
    if env_path.exists():
        load_dotenv(dotenv_path=env_path)
        print(f"✓ Loaded configuration from {env_path}")
    else:
        print("ℹ No .env file found, using environment variables or defaults")
except ImportError:
    print("ℹ python-dotenv not installed, using environment variables or defaults")


def get_env_bool(key: str, default: bool = False) -> bool:
    """
    Get boolean value from environment variable.
    
    Args:
        key: Environment variable name
        default: Default value if not found
        
    Returns:
        Boolean value
    """
    value = os.getenv(key, str(default))
    return value.lower() in ('true', '1', 'yes', 'on')


def get_env_int(key: str, default: int) -> int:
    """
    Get integer value from environment variable.
    
    Args:
        key: Environment variable name
        default: Default value if not found
        
    Returns:
        Integer value
    """
    try:
        return int(os.getenv(key, default))
    except ValueError:
        return default


def get_env_decimal(key: str, default: str) -> Decimal:
    """
    Get Decimal value from environment variable.
    
    Args:
        key: Environment variable name
        default: Default value as string
        
    Returns:
        Decimal value
    """
    try:
        return Decimal(os.getenv(key, default))
    except:
        return Decimal(default)


class AppConfig:
    """
    Application configuration loaded from environment variables.
    """
    
    # =============================================
    # Application Information
    # =============================================
    APP_NAME = "Stock Tracker Pro"
    APP_VERSION = "2.0.0"
    
    # =============================================
    # Flask Configuration
    # =============================================
    FLASK_APP = os.getenv('FLASK_APP', 'app.py')
    FLASK_ENV = os.getenv('FLASK_ENV', 'development')
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = get_env_bool('DEBUG', FLASK_ENV == 'development')
    TESTING = get_env_bool('TESTING', False)
    
    # =============================================
    # Server Configuration
    # =============================================
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = get_env_int('PORT', 5000)
    
    # =============================================
    # Request Settings
    # =============================================
    MAX_CONTENT_LENGTH = get_env_int('MAX_CONTENT_LENGTH', 16 * 1024 * 1024)  # 16MB
    
    # =============================================
    # Validation Limits
    # =============================================
    MAX_ENTRIES = get_env_int('MAX_ENTRIES_PER_CALCULATION', 50)
    MAX_QUANTITY = get_env_decimal('MAX_QUANTITY', '1000000')
    MIN_QUANTITY = get_env_decimal('MIN_QUANTITY', '0.0001')
    
    # =============================================
    # Session Configuration
    # =============================================
    SESSION_COOKIE_SECURE = get_env_bool('SESSION_COOKIE_SECURE', False)
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = os.getenv('SESSION_COOKIE_SAMESITE', 'Lax')
    PERMANENT_SESSION_LIFETIME = get_env_int('PERMANENT_SESSION_LIFETIME', 3600)
    
    # =============================================
    # API Configuration
    # =============================================
    API_RATE_LIMIT = get_env_int('API_RATE_LIMIT', 100)
    ENABLE_API = get_env_bool('ENABLE_API', True)
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', '*')
    
    # =============================================
    # Logging Configuration
    # =============================================
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'stock_tracker.log')
    
    # =============================================
    # Cache Configuration
    # =============================================
    CACHE_TYPE = os.getenv('CACHE_TYPE', 'simple')
    CACHE_DEFAULT_TIMEOUT = get_env_int('CACHE_DEFAULT_TIMEOUT', 300)
    
    # =============================================
    # Feature Flags
    # =============================================
    ENABLE_EXPORT_TXT = get_env_bool('ENABLE_EXPORT_TXT', True)
    ENABLE_EXPORT_CSV = get_env_bool('ENABLE_EXPORT_CSV', True)
    ENABLE_EXPORT_JSON = get_env_bool('ENABLE_EXPORT_JSON', True)
    ENABLE_CHARTS = get_env_bool('ENABLE_CHARTS', True)
    ENABLE_REAL_TIME_VALIDATION = get_env_bool('ENABLE_REAL_TIME_VALIDATION', True)
    
    # =============================================
    # Database (for future use)
    # =============================================
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///stock_tracker.db')
    
    # =============================================
    # Email (for future use)
    # =============================================
    MAIL_SERVER = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
    MAIL_PORT = get_env_int('MAIL_PORT', 587)
    MAIL_USE_TLS = get_env_bool('MAIL_USE_TLS', True)
    MAIL_USERNAME = os.getenv('MAIL_USERNAME', '')
    MAIL_PASSWORD = os.getenv('MAIL_PASSWORD', '')
    
    # =============================================
    # Analytics (for future use)
    # =============================================
    GOOGLE_ANALYTICS_ID = os.getenv('GOOGLE_ANALYTICS_ID', '')
    
    @classmethod
    def get_config_summary(cls) -> dict:
        """
        Get a summary of current configuration.
        
        Returns:
            Dictionary with configuration summary
        """
        return {
            'environment': cls.FLASK_ENV,
            'debug_mode': cls.DEBUG,
            'host': cls.HOST,
            'port': cls.PORT,
            'api_enabled': cls.ENABLE_API,
            'max_entries': cls.MAX_ENTRIES,
            'features': {
                'export_txt': cls.ENABLE_EXPORT_TXT,
                'export_csv': cls.ENABLE_EXPORT_CSV,
                'export_json': cls.ENABLE_EXPORT_JSON,
                'charts': cls.ENABLE_CHARTS,
                'real_time_validation': cls.ENABLE_REAL_TIME_VALIDATION,
            }
        }
    
    @classmethod
    def validate_config(cls):
        """
        Validate configuration and warn about potential issues.
        
        Raises:
            ValueError: If critical configuration is invalid
        """
        errors = []
        warnings = []
        
        # Check critical settings
        if cls.FLASK_ENV == 'production':
            if cls.SECRET_KEY == 'dev-secret-key-change-in-production':
                errors.append("SECRET_KEY must be changed in production!")
            
            if cls.DEBUG:
                warnings.append("DEBUG mode should be disabled in production")
            
            if not cls.SESSION_COOKIE_SECURE:
                warnings.append("SESSION_COOKIE_SECURE should be True in production with HTTPS")
        
        # Validate numeric values
        if cls.PORT < 1 or cls.PORT > 65535:
            errors.append(f"Invalid PORT: {cls.PORT}. Must be between 1-65535")
        
        if cls.MAX_QUANTITY <= cls.MIN_QUANTITY:
            errors.append("MAX_QUANTITY must be greater than MIN_QUANTITY")
        
        if cls.MAX_ENTRIES < 1:
            errors.append("MAX_ENTRIES must be at least 1")
        
        # Print warnings
        for warning in warnings:
            print(f"⚠️  WARNING: {warning}")
        
        # Raise errors
        if errors:
            raise ValueError("Configuration errors:\n" + "\n".join(f"  - {e}" for e in errors))
        
        print("✓ Configuration validated successfully")
    
    @classmethod
    def print_config(cls):
        """Print current configuration (for debugging)."""
        print("\n" + "="*50)
        print("📊 Stock Tracker Pro - Configuration")
        print("="*50)
        print(f"Environment:     {cls.FLASK_ENV}")
        print(f"Debug Mode:      {cls.DEBUG}")
        print(f"Host:            {cls.HOST}")
        print(f"Port:            {cls.PORT}")
        print(f"API Enabled:     {cls.ENABLE_API}")
        print(f"Max Entries:     {cls.MAX_ENTRIES}")
        print(f"Max Quantity:    {cls.MAX_QUANTITY}")
        print(f"Min Quantity:    {cls.MIN_QUANTITY}")
        print("="*50 + "\n")


# Create default config instance
config = AppConfig()


# Environment-specific configurations
class DevelopmentConfig(AppConfig):
    """Development-specific configuration."""
    DEBUG = True
    TESTING = False


class ProductionConfig(AppConfig):
    """Production-specific configuration."""
    DEBUG = False
    TESTING = False
    SESSION_COOKIE_SECURE = True


class TestingConfig(AppConfig):
    """Testing-specific configuration."""
    DEBUG = True
    TESTING = True
    WTF_CSRF_ENABLED = False


# Configuration selector
def get_config(env=None):
    """
    Get configuration based on environment.
    
    Args:
        env: Environment name ('development', 'production', 'testing')
             If None, uses FLASK_ENV environment variable
    
    Returns:
        Configuration class
    """
    if env is None:
        env = os.getenv('FLASK_ENV', 'development')
    
    config_map = {
        'development': DevelopmentConfig,
        'production': ProductionConfig,
        'testing': TestingConfig,
    }
    
    return config_map.get(env, DevelopmentConfig)()


# Auto-validate configuration on import
if __name__ != '__main__':
    try:
        config.validate_config()
    except ValueError as e:
        print(f"❌ Configuration Error: {e}")
        if config.FLASK_ENV == 'production':
            raise
        else:
            print("⚠️  Continuing with invalid configuration (development mode)")


# Export for use in other modules
__all__ = [
    'config',
    'AppConfig',
    'DevelopmentConfig',
    'ProductionConfig',
    'TestingConfig',
    'get_config'
]


# Print configuration summary when run directly
if __name__ == '__main__':
    config.print_config()
    print("\nConfiguration Summary:")
    import json
    print(json.dumps(config.get_config_summary(), indent=2))