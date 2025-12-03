"""
Category Repository Module.
Handles data access operations for categories.
"""
from typing import Dict, List, Optional
from repositories.base_repository import BaseRepository
from utils.database_connection import DatabaseConnection


class CategoryRepository(BaseRepository):
    """Repository for managing category data access."""
    
    def __init__(self):
        """Initialize the category repository."""
        self.db = DatabaseConnection()
        self.collection_name = 'categories'
    
    def get_all(self) -> List[Dict]:
        """
        Retrieve all categories.
        
        Returns:
            List of all categories
        """
        return self.db.get_collection(self.collection_name)
    
    def get_by_id(self, entity_id: int) -> Optional[Dict]:
        """
        Retrieve a category by its ID.
        
        Args:
            entity_id: The category ID
            
        Returns:
            The category if found, None otherwise
        """
        categories = self.get_all()
        return next((c for c in categories if c['id'] == entity_id), None)
    
    def get_by_name(self, name: str) -> Optional[Dict]:
        """
        Retrieve a category by its name.
        
        Args:
            name: The category name
            
        Returns:
            The category if found, None otherwise
        """
        categories = self.get_all()
        return next((c for c in categories if c['name'].lower() == name.lower()), None)
    
    def create(self, entity: Dict) -> Dict:
        """
        Create a new category.
        
        Args:
            entity: The category data
            
        Returns:
            The created category
        """
        self.db.add_to_collection(self.collection_name, entity)
        return entity
    
    def update(self, entity_id: int, entity_data: Dict) -> Optional[Dict]:
        """
        Update an existing category.
        
        Args:
            entity_id: The category ID
            entity_data: The new category data
            
        Returns:
            The updated category if found, None otherwise
        """
        categories = self.get_all()
        for i, category in enumerate(categories):
            if category['id'] == entity_id:
                categories[i].update(entity_data)
                self.db.update_collection(self.collection_name, categories)
                return categories[i]
        return None
    
    def delete(self, entity_id: int) -> bool:
        """
        Delete a category by its ID.
        
        Args:
            entity_id: The category ID
            
        Returns:
            True if deleted, False if not found
        """
        categories = self.get_all()
        filtered = [c for c in categories if c['id'] != entity_id]
        
        if len(filtered) < len(categories):
            self.db.update_collection(self.collection_name, filtered)
            return True
        return False
    
    def delete_by_name(self, name: str) -> bool:
        """
        Delete a category by its name.
        
        Args:
            name: The category name
            
        Returns:
            True if deleted, False if not found
        """
        categories = self.get_all()
        filtered = [c for c in categories if c['name'].lower() != name.lower()]
        
        if len(filtered) < len(categories):
            self.db.update_collection(self.collection_name, filtered)
            return True
        return False
