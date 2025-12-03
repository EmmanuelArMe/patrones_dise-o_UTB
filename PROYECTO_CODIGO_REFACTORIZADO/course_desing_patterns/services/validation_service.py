"""
Validation Service Module with Strategy Pattern.
Provides flexible validation strategies for different entities.
"""
from abc import ABC, abstractmethod
from typing import Dict, Tuple


class ValidationStrategy(ABC):
    """
    Abstract base class for validation strategies.
    Follows Strategy Pattern for extensible validation.
    """
    
    @abstractmethod
    def validate(self, data: Dict) -> Tuple[bool, str]:
        """
        Validate entity data.
        
        Args:
            data: The data to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        pass


class ProductValidationStrategy(ValidationStrategy):
    """Validation strategy for products."""
    
    def validate(self, data: Dict) -> Tuple[bool, str]:
        """
        Validate product data.
        
        Args:
            data: Product data to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not data.get('name'):
            return False, "Product name is required"
        
        if len(data['name'].strip()) < 2:
            return False, "Product name must be at least 2 characters"
        
        if not data.get('category'):
            return False, "Product category is required"
        
        if 'price' not in data:
            return False, "Product price is required"
        
        try:
            price = float(data['price'])
            if price <= 0:
                return False, "Product price must be positive"
        except (ValueError, TypeError):
            return False, "Product price must be a valid number"
        
        return True, ""


class CategoryValidationStrategy(ValidationStrategy):
    """Validation strategy for categories."""
    
    def validate(self, data: Dict) -> Tuple[bool, str]:
        """
        Validate category data.
        
        Args:
            data: Category data to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not data.get('name'):
            return False, "Category name is required"
        
        if len(data['name'].strip()) < 2:
            return False, "Category name must be at least 2 characters"
        
        if len(data['name'].strip()) > 50:
            return False, "Category name must be less than 50 characters"
        
        return True, ""


class FavoriteValidationStrategy(ValidationStrategy):
    """Validation strategy for favorites."""
    
    def validate(self, data: Dict) -> Tuple[bool, str]:
        """
        Validate favorite data.
        
        Args:
            data: Favorite data to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if 'user_id' not in data:
            return False, "User ID is required"
        
        if 'product_id' not in data:
            return False, "Product ID is required"
        
        try:
            user_id = int(data['user_id'])
            product_id = int(data['product_id'])
            
            if user_id <= 0 or product_id <= 0:
                return False, "User ID and Product ID must be positive"
        except (ValueError, TypeError):
            return False, "User ID and Product ID must be valid integers"
        
        return True, ""


class ValidationService:
    """
    Service for validating entities using appropriate strategies.
    """
    
    def __init__(self):
        """Initialize validation service with available strategies."""
        self.strategies = {
            'product': ProductValidationStrategy(),
            'category': CategoryValidationStrategy(),
            'favorite': FavoriteValidationStrategy()
        }
    
    def validate(self, entity_type: str, data: Dict) -> Tuple[bool, str]:
        """
        Validate data using the appropriate strategy.
        
        Args:
            entity_type: Type of entity ('product', 'category', 'favorite')
            data: Data to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        strategy = self.strategies.get(entity_type)
        
        if not strategy:
            return False, f"No validation strategy found for {entity_type}"
        
        return strategy.validate(data)
