"""
Database Connection Module with Singleton Pattern.
Ensures only one instance of database connection exists throughout the application.
"""
import json
from threading import Lock
from typing import Dict, List, Optional
from utils.logger import Logger

# Constants
DB_NOT_CONNECTED_MSG = "Database not connected"


class DatabaseConnection:
    """
    Singleton Database Connection class.
    Manages connection to JSON file database with thread-safety.
    """
    
    _instance = None
    _lock = Lock()
    
    def __new__(cls, json_file_path: str = 'db.json'):
        """
        Create or return the singleton instance.
        Thread-safe implementation using double-checked locking.
        """
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance
    
    def __init__(self, json_file_path: str = 'db.json'):
        """
        Initialize the database connection.
        Only runs once due to singleton pattern.
        """
        if self._initialized:
            return
        
        self.json_file_path = json_file_path
        self.data = None
        self._initialized = True
        self.logger = Logger()
        self.connect()
    
    def connect(self) -> None:
        """
        Establish connection to the JSON database file.
        
        Raises:
            FileNotFoundError: If the database file doesn't exist
            json.JSONDecodeError: If the file contains invalid JSON
        """
        try:
            with open(self.json_file_path, 'r', encoding='utf-8') as json_file:
                self.data = json.load(json_file)
            self.logger.info(f"Successfully connected to database: {self.json_file_path}")
        except FileNotFoundError:
            self.logger.error(f"Database file not found: {self.json_file_path}")
            raise
        except json.JSONDecodeError as e:
            self.logger.error(f"Invalid JSON in database file: {e}")
            raise
    
    def _save(self) -> None:
        """
        Save the current data to the JSON file.
        
        Raises:
            IOError: If unable to write to file
        """
        if not self.data:
            raise ValueError("No data to save")
        
        try:
            with open(self.json_file_path, 'w', encoding='utf-8') as json_file:
                json.dump(self.data, json_file, indent=4, ensure_ascii=False)
            self.logger.debug("Database saved successfully")
        except IOError as e:
            self.logger.error(f"Error saving database: {e}")
            raise
    
    def get_collection(self, collection_name: str) -> List[Dict]:
        """
        Get a collection from the database.
        
        Args:
            collection_name: Name of the collection to retrieve
            
        Returns:
            List of items in the collection, empty list if not found
        """
        if not self.data:
            self.logger.warning(DB_NOT_CONNECTED_MSG)
            return []
        
        return self.data.get(collection_name, [])
    
    def add_to_collection(self, collection_name: str, item: Dict) -> None:
        """
        Add an item to a collection.
        
        Args:
            collection_name: Name of the collection
            item: Item to add to the collection
            
        Raises:
            ValueError: If data is not loaded
        """
        if not self.data:
            raise ValueError("Database not connected")
        
        collection = self.data.get(collection_name, [])
        collection.append(item)
        self.data[collection_name] = collection
        self._save()
        self.logger.info(f"Added item to {collection_name}")
    
    def update_collection(self, collection_name: str, items: List[Dict]) -> None:
        """
        Replace a collection with new items.
        
        Args:
            collection_name: Name of the collection
            items: New list of items
            
        Raises:
            ValueError: If data is not loaded
        """
        if not self.data:
            raise ValueError(DB_NOT_CONNECTED_MSG)
        
        self.data[collection_name] = items
        self._save()
        self.logger.info(f"Updated {collection_name} collection")
    
    # Legacy methods for backward compatibility
    def get_products(self) -> List[Dict]:
        """Get all products. (Legacy method)"""
        return self.get_collection('products')
    
    def add_product(self, new_product: Dict) -> None:
        """Add a product. (Legacy method)"""
        self.add_to_collection('products', new_product)
    
    def get_categories(self) -> List[Dict]:
        """Get all categories. (Legacy method)"""
        return self.get_collection('categories')
    
    def add_category(self, new_category: Dict) -> None:
        """Add a category. (Legacy method)"""
        self.add_to_collection('categories', new_category)
    
    def remove_category(self, category_name: str) -> None:
        """Remove a category. (Legacy method)"""
        if not self.data:
            raise ValueError(DB_NOT_CONNECTED_MSG)
        
        categories = self.get_categories()
        categories = [cat for cat in categories if cat["name"] != category_name]
        self.update_collection('categories', categories)
    
    def get_favorites(self) -> List[Dict]:
        """Get all favorites. (Legacy method)"""
        return self.get_collection('favorites')
    
    def add_favorite(self, new_favorite: Dict) -> None:
        """Add a favorite. (Legacy method)"""
        self.add_to_collection('favorites', new_favorite)




            

