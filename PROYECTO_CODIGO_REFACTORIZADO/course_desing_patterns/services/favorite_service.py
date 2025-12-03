"""
Favorite Service Module.
Contains business logic for favorite operations.
"""
from typing import Dict, List
from repositories.favorite_repository import FavoriteRepository
from services.validation_service import FavoriteValidationStrategy
from services.entity_factory import EntityFactory
from utils.logger import Logger


class FavoriteService:
    """Service for managing favorite business logic."""
    
    def __init__(self):
        """Initialize the favorite service."""
        self.repository = FavoriteRepository()
        self.validator = FavoriteValidationStrategy()
        self.logger = Logger()
    
    def get_favorites(self, user_id: int = None) -> List[Dict]:
        """
        Get favorites with optional filtering by user.
        
        Args:
            user_id: Optional user ID to filter favorites
            
        Returns:
            List of favorites
        """
        try:
            if user_id is not None:
                favorites = self.repository.get_by_user(user_id)
            else:
                favorites = self.repository.get_all()
            
            return favorites
        except Exception as e:
            self.logger.error(f"Error getting favorites: {e}")
            raise
    
    def add_favorite(self, data: Dict) -> Dict:
        """
        Add a product to favorites.
        
        Args:
            data: Favorite data (user_id, product_id)
            
        Returns:
            Created favorite data
            
        Raises:
            ValueError: If validation fails or favorite already exists
        """
        # Validate data
        is_valid, error_message = self.validator.validate(data)
        if not is_valid:
            raise ValueError(error_message)
        
        try:
            # Check if favorite already exists
            if self.repository.exists(data['user_id'], data['product_id']):
                raise ValueError("Product already in favorites")
            
            # Create favorite entity
            favorite = EntityFactory.create_favorite(
                data['user_id'],
                data['product_id']
            )
            
            # Save to repository
            created_favorite = self.repository.create(favorite)
            self.logger.info(f"Favorite added: User {data['user_id']}, Product {data['product_id']}")
            
            return created_favorite
        except ValueError:
            raise
        except Exception as e:
            self.logger.error(f"Error adding favorite: {e}")
            raise
    
    def remove_favorite(self, user_id: int, product_id: int) -> bool:
        """
        Remove a product from favorites.
        
        Args:
            user_id: User ID
            product_id: Product ID
            
        Returns:
            True if removed, False if not found
        """
        try:
            deleted = self.repository.delete_by_user_and_product(user_id, product_id)
            if deleted:
                self.logger.info(f"Favorite removed: User {user_id}, Product {product_id}")
            return deleted
        except Exception as e:
            self.logger.error(f"Error removing favorite: {e}")
            raise
