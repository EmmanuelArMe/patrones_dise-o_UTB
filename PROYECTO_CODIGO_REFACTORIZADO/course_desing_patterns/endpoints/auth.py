"""
Authentication Endpoint Module.
Handles user authentication and token generation.
"""
from flask import request
from flask_restful import Resource
from services.auth_service import AuthService
from utils.response_formatter import ResponseFormatter
from config import Config


class AuthenticationResource(Resource):
    """REST resource for authentication operations."""
    
    def __init__(self):
        """Initialize the authentication resource."""
        self.auth_service = AuthService()
    
    def post(self):
        """
        Authenticate user and return token.
        
        Request Body:
            username (str): User's username
            password (str): User's password
            
        Returns:
            200: Authentication successful with token
            401: Invalid credentials
        """
        data = request.get_json()
        
        if not data:
            return ResponseFormatter.error("Request body is required", Config.HTTP_400_BAD_REQUEST)
        
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return ResponseFormatter.error("Username and password are required", Config.HTTP_400_BAD_REQUEST)
        
        result = self.auth_service.authenticate(username, password)
        
        if result:
            return result, Config.HTTP_200_OK
        else:
            return ResponseFormatter.unauthorized("Invalid credentials")



