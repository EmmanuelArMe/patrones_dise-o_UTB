"""
Base Repository Module.
Defines abstract interface for all repositories following Repository Pattern.
"""
from abc import ABC, abstractmethod
from typing import Dict, List, Optional


class BaseRepository(ABC):
    """
    Abstract base class for all repositories.
    Defines common interface for data access operations.
    """
    
    @abstractmethod
    def get_all(self) -> List[Dict]:
        """
        Retrieve all entities.
        
        Returns:
            List of all entities
        """
        pass
    
    @abstractmethod
    def get_by_id(self, entity_id: int) -> Optional[Dict]:
        """
        Retrieve an entity by its ID.
        
        Args:
            entity_id: The ID of the entity
            
        Returns:
            The entity if found, None otherwise
        """
        pass
    
    @abstractmethod
    def create(self, entity: Dict) -> Dict:
        """
        Create a new entity.
        
        Args:
            entity: The entity data to create
            
        Returns:
            The created entity
        """
        pass
    
    @abstractmethod
    def update(self, entity_id: int, entity_data: Dict) -> Optional[Dict]:
        """
        Update an existing entity.
        
        Args:
            entity_id: The ID of the entity to update
            entity_data: The new data for the entity
            
        Returns:
            The updated entity if found, None otherwise
        """
        pass
    
    @abstractmethod
    def delete(self, entity_id: int) -> bool:
        """
        Delete an entity by its ID.
        
        Args:
            entity_id: The ID of the entity to delete
            
        Returns:
            True if deleted, False if not found
        """
        pass
