"""
Main Application Module.
Flask REST API for E-commerce platform with design patterns implementation.

This refactored version follows SOLID principles and implements multiple design patterns:
- Singleton: DatabaseConnection
- Repository: Data access layer
- Decorator: Authentication
- Strategy: Validation
- Factory: Entity creation
- Service Layer: Business logic
"""
from flask import Flask
from flask_restful import Api
from endpoints.auth import AuthenticationResource
from endpoints.products import ProductsResource
from endpoints.categories import CategoriesResource
from endpoints.favorites import FavoritesResource
from config import Config
from utils.logger import Logger
from utils.database_connection import DatabaseConnection


def create_app():
    """
    Application factory function.
    Creates and configures the Flask application.
    
    Returns:
        Flask app instance
    """
    app = Flask(__name__)
    app.config['DEBUG'] = Config.DEBUG
    
    # Initialize logger
    logger = Logger()
    logger.info("Starting E-commerce API application...")
    
    # Initialize database connection (Singleton)
    try:
        DatabaseConnection(Config.DATABASE_PATH)
        logger.info("Database connection initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise
    
    # Initialize API
    api = Api(app)
    
    # Register resources (endpoints)
    api.add_resource(AuthenticationResource, '/auth')
    api.add_resource(ProductsResource, '/products', '/products/<int:product_id>')
    api.add_resource(CategoriesResource, '/categories', '/categories/<int:category_id>')
    api.add_resource(FavoritesResource, '/favorites')
    
    logger.info("API resources registered successfully")
    
    return app


if __name__ == '__main__':
    app = create_app()
    
    # Run the application
    logger = Logger()
    logger.info(f"Starting Flask server on {Config.HOST}:{Config.PORT}")
    
    app.run(
        debug=Config.DEBUG,
        host=Config.HOST,
        port=Config.PORT
    )

