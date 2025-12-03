"""
Product Repository Module.
Handles data access operations for products.
"""
from typing import Dict, List, Optional
from repositories.base_repository import BaseRepository
from utils.database_connection import DatabaseConnection


class ProductRepository(BaseRepository):
    """Repository for managing product data access."""
    
    def __init__(self):
        """Initialize the product repository."""
        self.db = DatabaseConnection()
        self.collection_name = 'products'
    
    def get_all(self) -> List[Dict]:
        """
        Retrieve all products.
        
        Returns:
            List of all products
        """
        return self.db.get_collection(self.collection_name)
    
    def get_by_id(self, entity_id: int) -> Optional[Dict]:
        """
        Retrieve a product by its ID.
        
        Args:
            entity_id: The product ID
            
        Returns:
            The product if found, None otherwise
        """
        products = self.get_all()
        return next((p for p in products if p['id'] == entity_id), None)
    
    def create(self, entity: Dict) -> Dict:
        """
        Create a new product.
        
        Args:
            entity: The product data
            
        Returns:
            The created product
        """
        self.db.add_to_collection(self.collection_name, entity)
        return entity
    
    def update(self, entity_id: int, entity_data: Dict) -> Optional[Dict]:
        """
        Update an existing product.
        
        Args:
            entity_id: The product ID
            entity_data: The new product data
            
        Returns:
            The updated product if found, None otherwise
        """
        products = self.get_all()
        for i, product in enumerate(products):
            if product['id'] == entity_id:
                products[i].update(entity_data)
                self.db.update_collection(self.collection_name, products)
                return products[i]
        return None
    
    def delete(self, entity_id: int) -> bool:
        """
        Delete a product by its ID.
        
        Args:
            entity_id: The product ID
            
        Returns:
            True if deleted, False if not found
        """
        products = self.get_all()
        filtered = [p for p in products if p['id'] != entity_id]
        
        if len(filtered) < len(products):
            self.db.update_collection(self.collection_name, filtered)
            return True
        return False
    
    def filter_by_category(self, category: str) -> List[Dict]:
        """
        Filter products by category.
        
        Args:
            category: The category name
            
        Returns:
            List of products in the category
        """
        products = self.get_all()
        return [p for p in products if p['category'].lower() == category.lower()]
