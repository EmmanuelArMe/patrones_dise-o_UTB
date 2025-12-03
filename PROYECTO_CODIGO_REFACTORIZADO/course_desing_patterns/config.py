"""
Configuration module for the application.
Centralizes all configuration settings and environment variables.
"""
import os


class Config:
    """Application configuration class."""
    
    # Database Configuration
    DATABASE_PATH = os.getenv('DATABASE_PATH', 'db.json')
    
    # Authentication Configuration
    AUTH_TOKEN = os.getenv('AUTH_TOKEN', 'abcd12345')
    AUTH_USERNAME = os.getenv('AUTH_USERNAME', 'student')
    AUTH_PASSWORD = os.getenv('AUTH_PASSWORD', 'desingp')
    
    # Flask Configuration
    DEBUG = os.getenv('DEBUG', 'True') == 'True'
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))
    
    # API Configuration
    API_VERSION = 'v1'
    
    # HTTP Status Codes (for consistency)
    HTTP_200_OK = 200
    HTTP_201_CREATED = 201
    HTTP_400_BAD_REQUEST = 400
    HTTP_401_UNAUTHORIZED = 401
    HTTP_404_NOT_FOUND = 404
    HTTP_500_INTERNAL_SERVER_ERROR = 500
