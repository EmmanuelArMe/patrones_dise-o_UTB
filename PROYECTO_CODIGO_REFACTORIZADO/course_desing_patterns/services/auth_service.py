"""
Authentication Service Module.
Handles authentication logic.
"""
from typing import Optional
from config import Config
from utils.logger import Logger


class AuthService:
    """Service for handling authentication operations."""
    
    def __init__(self):
        """Initialize the authentication service."""
        self.logger = Logger()
    
    @staticmethod
    def validate_credentials(username: str, password: str) -> bool:
        """
        Validate user credentials.
        
        Args:
            username: The username to validate
            password: The password to validate
            
        Returns:
            True if credentials are valid, False otherwise
        """
        return (username == Config.AUTH_USERNAME and 
                password == Config.AUTH_PASSWORD)
    
    @staticmethod
    def generate_token() -> str:
        """
        Generate an authentication token.
        
        Returns:
            Authentication token
        """
        return Config.AUTH_TOKEN
    
    @staticmethod
    def validate_token(token: str) -> bool:
        """
        Validate an authentication token.
        
        Args:
            token: The token to validate
            
        Returns:
            True if token is valid, False otherwise
        """
        return token == Config.AUTH_TOKEN
    
    def authenticate(self, username: str, password: str) -> Optional[dict]:
        """
        Authenticate a user and return token.
        
        Args:
            username: The username
            password: The password
            
        Returns:
            Dictionary with token if successful, error message if not
        """
        if self.validate_credentials(username, password):
            token = self.generate_token()
            self.logger.info(f"User '{username}' authenticated successfully")
            return {'token': token}
        else:
            self.logger.warning(f"Failed authentication attempt for user '{username}'")
            return None
