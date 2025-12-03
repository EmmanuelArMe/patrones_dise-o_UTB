"""
Entity Factory Module.
Centralizes entity creation with consistent ID generation and data formatting.
"""
from typing import Dict
from repositories.product_repository import ProductRepository
from repositories.category_repository import CategoryRepository


class EntityFactory:
    """
    Factory class for creating entities.
    Follows Factory Pattern to centralize object creation.
    """
    
    @staticmethod
    def create_product(name: str, category: str, price: float, 
                      product_repo: ProductRepository) -> Dict:
        """
        Create a product entity with auto-generated ID.
        
        Args:
            name: Product name
            category: Product category
            price: Product price
            product_repo: Repository to check existing IDs
            
        Returns:
            Dictionary representing the product
        """
        products = product_repo.get_all()
        new_id = max([p['id'] for p in products], default=0) + 1
        
        return {
            'id': new_id,
            'name': name.strip(),
            'category': category.strip(),
            'price': round(float(price), 2)
        }
    
    @staticmethod
    def create_category(name: str, category_repo: CategoryRepository) -> Dict:
        """
        Create a category entity with auto-generated ID.
        
        Args:
            name: Category name
            category_repo: Repository to check existing IDs
            
        Returns:
            Dictionary representing the category
        """
        categories = category_repo.get_all()
        new_id = max([c['id'] for c in categories], default=0) + 1
        
        return {
            'id': new_id,
            'name': name.strip()
        }
    
    @staticmethod
    def create_favorite(user_id: int, product_id: int) -> Dict:
        """
        Create a favorite entity.
        
        Args:
            user_id: User ID
            product_id: Product ID
            
        Returns:
            Dictionary representing the favorite
        """
        return {
            'user_id': int(user_id),
            'product_id': int(product_id)
        }
