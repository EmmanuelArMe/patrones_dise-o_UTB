"""
Logging utility module.
Provides centralized logging configuration for the application.
"""
import logging
import sys
from datetime import datetime


class Logger:
    """Logger utility class with singleton pattern."""
    
    _instance = None
    _logger = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._setup_logger()
        return cls._instance
    
    @classmethod
    def _setup_logger(cls):
        """Configure the logger with appropriate handlers and formatters."""
        cls._logger = logging.getLogger('course_design_patterns')
        cls._logger.setLevel(logging.DEBUG)
        
        # Console Handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(formatter)
        
        # Add handler
        if not cls._logger.handlers:
            cls._logger.addHandler(console_handler)
    
    @classmethod
    def get_logger(cls):
        """Get the logger instance."""
        if cls._logger is None:
            cls._setup_logger()
        return cls._logger
    
    @classmethod
    def info(cls, message: str):
        """Log info message."""
        cls.get_logger().info(message)
    
    @classmethod
    def error(cls, message: str):
        """Log error message."""
        cls.get_logger().error(message)
    
    @classmethod
    def warning(cls, message: str):
        """Log warning message."""
        cls.get_logger().warning(message)
    
    @classmethod
    def debug(cls, message: str):
        """Log debug message."""
        cls.get_logger().debug(message)
