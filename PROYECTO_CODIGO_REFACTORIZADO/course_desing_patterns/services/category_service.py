"""
Category Service Module.
Contains business logic for category operations.
"""
from typing import Dict, List, Optional
from repositories.category_repository import CategoryRepository
from services.validation_service import CategoryValidationStrategy
from services.entity_factory import EntityFactory
from utils.logger import Logger


class CategoryService:
    """Service for managing category business logic."""
    
    def __init__(self):
        """Initialize the category service."""
        self.repository = CategoryRepository()
        self.validator = CategoryValidationStrategy()
        self.logger = Logger()
    
    def get_categories(self, category_id: Optional[int] = None):
        """
        Get categories with optional filtering by ID.
        
        Args:
            category_id: Optional category ID to get specific category
            
        Returns:
            Category/categories data or None
        """
        try:
            if category_id is not None:
                category = self.repository.get_by_id(category_id)
                return category
            
            categories = self.repository.get_all()
            return categories
        except Exception as e:
            self.logger.error(f"Error getting categories: {e}")
            raise
    
    def create_category(self, data: Dict) -> Dict:
        """
        Create a new category.
        
        Args:
            data: Category data (name)
            
        Returns:
            Created category data
            
        Raises:
            ValueError: If validation fails or category already exists
        """
        # Validate data
        is_valid, error_message = self.validator.validate(data)
        if not is_valid:
            raise ValueError(error_message)
        
        try:
            # Check if category already exists
            existing = self.repository.get_by_name(data['name'])
            if existing:
                raise ValueError("Category already exists")
            
            # Create category entity
            category = EntityFactory.create_category(
                data['name'],
                self.repository
            )
            
            # Save to repository
            created_category = self.repository.create(category)
            self.logger.info(f"Category created: {created_category['name']} (ID: {created_category['id']})")
            
            return created_category
        except ValueError:
            raise
        except Exception as e:
            self.logger.error(f"Error creating category: {e}")
            raise
    
    def update_category(self, category_id: int, data: Dict) -> Optional[Dict]:
        """
        Update an existing category.
        
        Args:
            category_id: ID of category to update
            data: New category data
            
        Returns:
            Updated category data or None if not found
            
        Raises:
            ValueError: If validation fails
        """
        # Validate data
        is_valid, error_message = self.validator.validate(data)
        if not is_valid:
            raise ValueError(error_message)
        
        try:
            updated_category = self.repository.update(category_id, data)
            if updated_category:
                self.logger.info(f"Category updated: ID {category_id}")
            return updated_category
        except Exception as e:
            self.logger.error(f"Error updating category: {e}")
            raise
    
    def delete_category(self, category_name: str) -> bool:
        """
        Delete a category by name.
        
        Args:
            category_name: Name of category to delete
            
        Returns:
            True if deleted, False if not found
        """
        try:
            deleted = self.repository.delete_by_name(category_name)
            if deleted:
                self.logger.info(f"Category deleted: {category_name}")
            return deleted
        except Exception as e:
            self.logger.error(f"Error deleting category: {e}")
            raise
