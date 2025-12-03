"""
Product Service Module.
Contains business logic for product operations.
"""
from typing import Dict, List, Optional
from repositories.product_repository import ProductRepository
from services.validation_service import ProductValidationStrategy
from services.entity_factory import EntityFactory
from utils.logger import Logger


class ProductService:
    """Service for managing product business logic."""
    
    def __init__(self):
        """Initialize the product service."""
        self.repository = ProductRepository()
        self.validator = ProductValidationStrategy()
        self.logger = Logger()
    
    def get_products(self, product_id: Optional[int] = None, 
                    category: Optional[str] = None):
        """
        Get products with optional filtering.
        
        Args:
            product_id: Optional product ID to get specific product
            category: Optional category to filter by
            
        Returns:
            Product(s) data or error
        """
        try:
            if product_id is not None:
                product = self.repository.get_by_id(product_id)
                if product:
                    return product
                return None
            
            if category:
                products = self.repository.filter_by_category(category)
            else:
                products = self.repository.get_all()
            
            return products
        except Exception as e:
            self.logger.error(f"Error getting products: {e}")
            raise
    
    def create_product(self, data: Dict) -> Dict:
        """
        Create a new product.
        
        Args:
            data: Product data (name, category, price)
            
        Returns:
            Created product data
            
        Raises:
            ValueError: If validation fails
        """
        # Validate data
        is_valid, error_message = self.validator.validate(data)
        if not is_valid:
            raise ValueError(error_message)
        
        try:
            # Create product entity
            product = EntityFactory.create_product(
                data['name'],
                data['category'],
                data['price'],
                self.repository
            )
            
            # Save to repository
            created_product = self.repository.create(product)
            self.logger.info(f"Product created: {created_product['name']} (ID: {created_product['id']})")
            
            return created_product
        except Exception as e:
            self.logger.error(f"Error creating product: {e}")
            raise
    
    def update_product(self, product_id: int, data: Dict) -> Optional[Dict]:
        """
        Update an existing product.
        
        Args:
            product_id: ID of product to update
            data: New product data
            
        Returns:
            Updated product data or None if not found
            
        Raises:
            ValueError: If validation fails
        """
        # Validate data
        is_valid, error_message = self.validator.validate(data)
        if not is_valid:
            raise ValueError(error_message)
        
        try:
            updated_product = self.repository.update(product_id, data)
            if updated_product:
                self.logger.info(f"Product updated: ID {product_id}")
            return updated_product
        except Exception as e:
            self.logger.error(f"Error updating product: {e}")
            raise
    
    def delete_product(self, product_id: int) -> bool:
        """
        Delete a product.
        
        Args:
            product_id: ID of product to delete
            
        Returns:
            True if deleted, False if not found
        """
        try:
            deleted = self.repository.delete(product_id)
            if deleted:
                self.logger.info(f"Product deleted: ID {product_id}")
            return deleted
        except Exception as e:
            self.logger.error(f"Error deleting product: {e}")
            raise
