"""
Favorite Repository Module.
Handles data access operations for favorites.
"""
from typing import Dict, List, Optional
from repositories.base_repository import BaseRepository
from utils.database_connection import DatabaseConnection


class FavoriteRepository(BaseRepository):
    """Repository for managing favorite data access."""
    
    def __init__(self):
        """Initialize the favorite repository."""
        self.db = DatabaseConnection()
        self.collection_name = 'favorites'
    
    def get_all(self) -> List[Dict]:
        """
        Retrieve all favorites.
        
        Returns:
            List of all favorites
        """
        return self.db.get_collection(self.collection_name)
    
    def get_by_id(self, entity_id: int) -> Optional[Dict]:
        """
        Retrieve a favorite by its ID.
        
        Args:
            entity_id: The favorite ID
            
        Returns:
            The favorite if found, None otherwise
        """
        favorites = self.get_all()
        return next((f for f in favorites if f.get('id') == entity_id), None)
    
    def get_by_user(self, user_id: int) -> List[Dict]:
        """
        Retrieve all favorites for a specific user.
        
        Args:
            user_id: The user ID
            
        Returns:
            List of favorites for the user
        """
        favorites = self.get_all()
        return [f for f in favorites if f['user_id'] == user_id]
    
    def create(self, entity: Dict) -> Dict:
        """
        Create a new favorite.
        
        Args:
            entity: The favorite data
            
        Returns:
            The created favorite
        """
        self.db.add_to_collection(self.collection_name, entity)
        return entity
    
    def update(self, entity_id: int, entity_data: Dict) -> Optional[Dict]:
        """
        Update an existing favorite.
        
        Args:
            entity_id: The favorite ID
            entity_data: The new favorite data
            
        Returns:
            The updated favorite if found, None otherwise
        """
        favorites = self.get_all()
        for i, favorite in enumerate(favorites):
            if favorite.get('id') == entity_id:
                favorites[i].update(entity_data)
                self.db.update_collection(self.collection_name, favorites)
                return favorites[i]
        return None
    
    def delete(self, entity_id: int) -> bool:
        """
        Delete a favorite by its ID.
        
        Args:
            entity_id: The favorite ID
            
        Returns:
            True if deleted, False if not found
        """
        favorites = self.get_all()
        filtered = [f for f in favorites if f.get('id') != entity_id]
        
        if len(filtered) < len(favorites):
            self.db.update_collection(self.collection_name, filtered)
            return True
        return False
    
    def delete_by_user_and_product(self, user_id: int, product_id: int) -> bool:
        """
        Delete a favorite by user ID and product ID.
        
        Args:
            user_id: The user ID
            product_id: The product ID
            
        Returns:
            True if deleted, False if not found
        """
        favorites = self.get_all()
        filtered = [
            f for f in favorites 
            if not (f['user_id'] == user_id and f['product_id'] == product_id)
        ]
        
        if len(filtered) < len(favorites):
            self.db.update_collection(self.collection_name, filtered)
            return True
        return False
    
    def exists(self, user_id: int, product_id: int) -> bool:
        """
        Check if a favorite exists for a user and product.
        
        Args:
            user_id: The user ID
            product_id: The product ID
            
        Returns:
            True if exists, False otherwise
        """
        favorites = self.get_all()
        return any(
            f['user_id'] == user_id and f['product_id'] == product_id 
            for f in favorites
        )
