"""
Authentication Decorator Module.
Provides decorator for token-based authentication in endpoints.
"""
from functools import wraps
from flask import request
from config import Config
from utils.response_formatter import ResponseFormatter


def token_required(f):
    """
    Decorator to require valid authentication token.
    
    Checks for Authorization header and validates the token.
    If token is missing or invalid, returns 401 Unauthorized.
    
    Usage:
        @token_required
        def get(self, product_id=None):
            # This code only runs if token is valid
            pass
    
    Args:
        f: The function to decorate
        
    Returns:
        Decorated function that checks authentication
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return ResponseFormatter.unauthorized('Access token not found')
        
        if token != Config.AUTH_TOKEN:
            return ResponseFormatter.unauthorized('Invalid token')
        
        return f(*args, **kwargs)
    
    return decorated_function
