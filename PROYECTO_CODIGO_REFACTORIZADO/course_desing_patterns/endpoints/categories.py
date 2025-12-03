"""
Categories Endpoint Module.
Handles category-related HTTP operations.
"""
from flask import request
from flask_restful import Resource, reqparse
from decorators.auth_decorator import token_required
from services.category_service import CategoryService
from utils.response_formatter import ResponseFormatter
from config import Config


class CategoriesResource(Resource):
    """REST resource for category operations."""
    
    def __init__(self):
        """Initialize the categories resource."""
        self.category_service = CategoryService()
        self.parser = reqparse.RequestParser()
    
    @token_required
    def get(self, category_id=None):
        """
        Get categories with optional filtering by ID.
        
        Args:
            category_id: Optional category ID from URL
            
        Returns:
            200: Category/categories data
            404: Category not found
        """
        try:
            result = self.category_service.get_categories(category_id)
            
            if category_id is not None and result is None:
                return ResponseFormatter.not_found("Category")
            
            return ResponseFormatter.success(result)
        except Exception as e:
            return ResponseFormatter.error(str(e), Config.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @token_required
    def post(self):
        """
        Create a new category.
        
        Request Body:
            name (str): Category name
            
        Returns:
            201: Category created successfully
            400: Validation error or category already exists
        """
        self.parser.add_argument('name', type=str, required=True, help='Name of the category')
        
        try:
            args = self.parser.parse_args()
            category_data = {'name': args['name']}
            
            created_category = self.category_service.create_category(category_data)
            return ResponseFormatter.created(created_category, "Category added successfully")
        except ValueError as e:
            return ResponseFormatter.error(str(e), Config.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return ResponseFormatter.error(str(e), Config.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @token_required
    def delete(self):
        """
        Delete a category by name.
        
        Request Body:
            name (str): Category name to delete
            
        Returns:
            200: Category deleted successfully
            404: Category not found
            400: Missing category name
        """
        self.parser.add_argument('name', type=str, required=True, help='Name of the category')
        
        try:
            args = self.parser.parse_args()
            category_name = args['name']
            
            if not category_name:
                return ResponseFormatter.error("Category name is required", Config.HTTP_400_BAD_REQUEST)
            
            deleted = self.category_service.delete_category(category_name)
            
            if deleted:
                return {'message': 'Category removed successfully'}, Config.HTTP_200_OK
            else:
                return ResponseFormatter.not_found("Category")
        except Exception as e:
            return ResponseFormatter.error(str(e), Config.HTTP_500_INTERNAL_SERVER_ERROR)

