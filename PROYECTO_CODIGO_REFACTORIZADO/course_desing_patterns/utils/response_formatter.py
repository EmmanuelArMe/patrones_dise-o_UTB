"""
Response formatter utility.
Standardizes API response format across all endpoints.
"""
from typing import Any, Dict, Tuple
from config import Config


class ResponseFormatter:
    """Utility class to format HTTP responses consistently."""
    
    @staticmethod
    def success(data: Any, status_code: int = Config.HTTP_200_OK) -> Tuple[Dict, int]:
        """
        Format a successful response.
        
        Args:
            data: The data to return
            status_code: HTTP status code (default: 200)
            
        Returns:
            Tuple of (response_dict, status_code)
        """
        return data, status_code
    
    @staticmethod
    def created(data: Any, message: str = "Resource created successfully") -> Tuple[Dict, int]:
        """
        Format a resource creation response.
        
        Args:
            data: The created resource data
            message: Success message
            
        Returns:
            Tuple of (response_dict, status_code)
        """
        return {
            'message': message,
            'data': data
        }, Config.HTTP_201_CREATED
    
    @staticmethod
    def error(message: str, status_code: int = Config.HTTP_400_BAD_REQUEST) -> Tuple[Dict, int]:
        """
        Format an error response.
        
        Args:
            message: Error message
            status_code: HTTP status code (default: 400)
            
        Returns:
            Tuple of (response_dict, status_code)
        """
        return {
            'message': message,
            'error': True
        }, status_code
    
    @staticmethod
    def unauthorized(message: str = "Unauthorized access") -> Tuple[Dict, int]:
        """
        Format an unauthorized response.
        
        Args:
            message: Error message
            
        Returns:
            Tuple of (response_dict, status_code)
        """
        return {
            'message': message,
            'error': True
        }, Config.HTTP_401_UNAUTHORIZED
    
    @staticmethod
    def not_found(resource: str = "Resource") -> Tuple[Dict, int]:
        """
        Format a not found response.
        
        Args:
            resource: Name of the resource that was not found
            
        Returns:
            Tuple of (response_dict, status_code)
        """
        return {
            'message': f'{resource} not found',
            'error': True
        }, Config.HTTP_404_NOT_FOUND
