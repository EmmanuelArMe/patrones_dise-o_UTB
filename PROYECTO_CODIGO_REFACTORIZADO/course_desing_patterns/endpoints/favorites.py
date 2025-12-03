"""
Favorites Endpoint Module.
Handles favorite products-related HTTP operations.
"""
from flask import request
from flask_restful import Resource, reqparse
from decorators.auth_decorator import token_required
from services.favorite_service import FavoriteService
from utils.response_formatter import ResponseFormatter
from config import Config


class FavoritesResource(Resource):
    """REST resource for favorite operations."""
    
    def __init__(self):
        """Initialize the favorites resource."""
        self.favorite_service = FavoriteService()
        self.parser = reqparse.RequestParser()
    
    @token_required
    def get(self):
        """
        Get all favorites.
        
        Query Parameters:
            user_id: Optional user ID to filter favorites
            
        Returns:
            200: List of favorites
        """
        user_id = request.args.get('user_id', type=int)
        
        try:
            favorites = self.favorite_service.get_favorites(user_id)
            return ResponseFormatter.success(favorites)
        except Exception as e:
            return ResponseFormatter.error(str(e), Config.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @token_required
    def post(self):
        """
        Add a product to favorites.
        
        Request Body:
            user_id (int): User ID
            product_id (int): Product ID
            
        Returns:
            201: Product added to favorites
            400: Validation error or already in favorites
        """
        self.parser.add_argument('user_id', type=int, required=True, help='User ID')
        self.parser.add_argument('product_id', type=int, required=True, help='Product ID')
        
        try:
            args = self.parser.parse_args()
            favorite_data = {
                'user_id': args['user_id'],
                'product_id': args['product_id']
            }
            
            created_favorite = self.favorite_service.add_favorite(favorite_data)
            return ResponseFormatter.created(created_favorite, "Product added to favorites")
        except ValueError as e:
            return ResponseFormatter.error(str(e), Config.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return ResponseFormatter.error(str(e), Config.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @token_required
    def delete(self):
        """
        Remove a product from favorites.
        
        Request Body:
            user_id (int): User ID
            product_id (int): Product ID
            
        Returns:
            200: Product removed from favorites
            404: Favorite not found
            400: Missing required fields
        """
        self.parser.add_argument('user_id', type=int, required=True, help='User ID')
        self.parser.add_argument('product_id', type=int, required=True, help='Product ID')
        
        try:
            args = self.parser.parse_args()
            user_id = args['user_id']
            product_id = args['product_id']
            
            deleted = self.favorite_service.remove_favorite(user_id, product_id)
            
            if deleted:
                return {'message': 'Product removed from favorites'}, Config.HTTP_200_OK
            else:
                return ResponseFormatter.not_found("Favorite")
        except Exception as e:
            return ResponseFormatter.error(str(e), Config.HTTP_500_INTERNAL_SERVER_ERROR)
