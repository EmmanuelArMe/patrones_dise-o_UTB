"""
Products Endpoint Module.
Handles product-related HTTP operations.
"""
from flask import request
from flask_restful import Resource, reqparse
from decorators.auth_decorator import token_required
from services.product_service import ProductService
from utils.response_formatter import ResponseFormatter
from config import Config


class ProductsResource(Resource):
    """REST resource for product operations."""
    
    def __init__(self):
        """Initialize the products resource."""
        self.product_service = ProductService()
        self.parser = reqparse.RequestParser()
    
    @token_required
    def get(self, product_id=None):
        """
        Get products with optional filtering.
        
        Args:
            product_id: Optional product ID from URL
            
        Query Parameters:
            category: Optional category filter
            
        Returns:
            200: Product(s) data
            404: Product not found
        """
        category = request.args.get('category')
        
        try:
            result = self.product_service.get_products(product_id, category)
            
            if product_id is not None and result is None:
                return ResponseFormatter.not_found("Product")
            
            return ResponseFormatter.success(result)
        except Exception as e:
            return ResponseFormatter.error(str(e), Config.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @token_required
    def post(self):
        """
        Create a new product.
        
        Request Body:
            name (str): Product name
            category (str): Product category
            price (float): Product price
            
        Returns:
            201: Product created successfully
            400: Validation error
        """
        self.parser.add_argument('name', type=str, required=True, help='Name of the product')
        self.parser.add_argument('category', type=str, required=True, help='Category of the product')
        self.parser.add_argument('price', type=float, required=True, help='Price of the product')
        
        try:
            args = self.parser.parse_args()
            product_data = {
                'name': args['name'],
                'category': args['category'],
                'price': args['price']
            }
            
            created_product = self.product_service.create_product(product_data)
            return ResponseFormatter.created(created_product, "Product added successfully")
        except ValueError as e:
            return ResponseFormatter.error(str(e), Config.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return ResponseFormatter.error(str(e), Config.HTTP_500_INTERNAL_SERVER_ERROR)


