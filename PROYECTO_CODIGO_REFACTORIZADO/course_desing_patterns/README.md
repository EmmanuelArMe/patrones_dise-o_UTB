# E-commerce REST API - Refactored with Design Patterns

## 🎯 Description

This is a **professionally refactored** REST API implementation that demonstrates best practices in software design. The original codebase has been completely restructured to follow **SOLID principles** and implement multiple **design patterns**.

### ✨ Key Improvements

- **7 Design Patterns Implemented**: Singleton, Repository, Decorator, Strategy, Factory, Service Layer, Dependency Injection
- **SOLID Principles**: Full compliance with all five principles
- **Clean Architecture**: Separated concerns with clear layers (Endpoints → Services → Repositories → Database)
- **44% Code Reduction**: Eliminated duplicate code through decorators and services
- **Professional Structure**: Organized folders for maintainability and scalability

### 📁 Project Structure

```
course_desing_patterns/
├── app.py                      # Application entry point with factory pattern
├── config.py                   # Centralized configuration
├── db.json                     # JSON database
├── requirements.txt            # Python dependencies
├── REFLECTION.md              # Detailed analysis and documentation
│
├── decorators/                 # Decorator pattern for cross-cutting concerns
│   ├── __init__.py
│   └── auth_decorator.py      # Token authentication decorator
│
├── endpoints/                  # REST API endpoints (thin controllers)
│   ├── __init__.py
│   ├── auth.py                # Authentication endpoint
│   ├── products.py            # Products CRUD operations
│   ├── categories.py          # Categories CRUD operations
│   └── favorites.py           # Favorites management
│
├── repositories/               # Repository pattern for data access
│   ├── __init__.py
│   ├── base_repository.py     # Abstract base repository
│   ├── product_repository.py
│   ├── category_repository.py
│   └── favorite_repository.py
│
├── services/                   # Business logic layer
│   ├── __init__.py
│   ├── auth_service.py        # Authentication logic
│   ├── product_service.py     # Product business logic
│   ├── category_service.py    # Category business logic
│   ├── favorite_service.py    # Favorite business logic
│   ├── validation_service.py  # Strategy pattern for validations
│   └── entity_factory.py      # Factory pattern for entity creation
│
└── utils/                      # Utility modules
    ├── __init__.py
    ├── database_connection.py  # Singleton database connection
    ├── logger.py              # Centralized logging
    └── response_formatter.py   # Standardized API responses
```

# 🚀 How to Run

### Prerequisites

- **Python 3.8+** - [Download here](https://www.python.org/downloads/)
- **Git Bash** (recommended) or any terminal
- **Insomnia** or **Postman** for API testing - [Download Insomnia](https://insomnia.rest/download) | [Download Postman](https://www.postman.com/downloads/)

### Installation Steps

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd course_desing_patterns
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   
   **Linux/Mac:**
   ```bash
   source venv/bin/activate
   ```
   
   **Windows (Git Bash):**
   ```bash
   source venv/Scripts/activate
   ```
   
   **Windows (CMD):**
   ```cmd
   venv\Scripts\activate.bat
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Test the API**
   - The server will start at `http://127.0.0.1:5000`
   - Use Insomnia or Postman to make requests
   - See the [Endpoints](#-endpoints) section below for available routes

### Environment Variables (Optional)

Create a `.env` file to customize configuration:

```env
DATABASE_PATH=db.json
AUTH_TOKEN=abcd12345
AUTH_USERNAME=student
AUTH_PASSWORD=desingp
DEBUG=True
HOST=0.0.0.0
PORT=5000
```

# 📡 API Endpoints

## Authentication

### 1. **Login** - Get authentication token
- **Method**: `POST`
- **Path**: `/auth`
- **Headers**: None required
- **Body**:
  ```json
  {
    "username": "student",
    "password": "desingp"
  }
  ```
- **Response (200)**:
  ```json
  {
    "token": "abcd12345"
  }
  ```
- **Response (401)**: Invalid credentials

**Important**: Copy the token from the response and use it in the `Authorization` header for all subsequent requests.

## Products

### 2. **Get All Products**
- **Method**: `GET`
- **Path**: `/products`
- **Headers**: `Authorization: abcd12345`
- **Response (200)**:
  ```json
  [
    {
      "id": 1,
      "name": "T-Shirt",
      "category": "men",
      "price": 20.99
    },
    ...
  ]
  ```

### 3. **Get Product by ID**
- **Method**: `GET`
- **Path**: `/products/{product_id}`
- **Headers**: `Authorization: abcd12345`
- **Example**: `/products/1`
- **Response (200)**: Single product object
- **Response (404)**: Product not found

### 4. **Get Products by Category**
- **Method**: `GET`
- **Path**: `/products?category={categoryName}`
- **Headers**: `Authorization: abcd12345`
- **Example**: `/products?category=men`
- **Response (200)**: Array of filtered products

### 5. **Create Product**
- **Method**: `POST`
- **Path**: `/products`
- **Headers**: `Authorization: abcd12345`
- **Body**:
  ```json
  {
    "name": "New T-Shirt",
    "category": "men",
    "price": 25.99
  }
  ```
- **Response (201)**:
  ```json
  {
    "message": "Product added successfully",
    "data": {
      "id": 25,
      "name": "New T-Shirt",
      "category": "men",
      "price": 25.99
    }
  }
  ```
- **Response (400)**: Validation error

## Categories

### 6. **Get All Categories**
- **Method**: `GET`
- **Path**: `/categories`
- **Headers**: `Authorization: abcd12345`
- **Response (200)**:
  ```json
  [
    {"id": 1, "name": "men"},
    {"id": 2, "name": "women"},
    {"id": 3, "name": "kids"}
  ]
  ```

### 7. **Get Category by ID**
- **Method**: `GET`
- **Path**: `/categories/{category_id}`
- **Headers**: `Authorization: abcd12345`
- **Example**: `/categories/1`
- **Response (200)**: Single category object
- **Response (404)**: Category not found

### 8. **Create Category**
- **Method**: `POST`
- **Path**: `/categories`
- **Headers**: `Authorization: abcd12345`
- **Body**:
  ```json
  {
    "name": "accessories"
  }
  ```
- **Response (201)**:
  ```json
  {
    "message": "Category added successfully",
    "data": {
      "id": 5,
      "name": "accessories"
    }
  }
  ```
- **Response (400)**: Validation error or category already exists

### 9. **Delete Category**
- **Method**: `DELETE`
- **Path**: `/categories`
- **Headers**: `Authorization: abcd12345`
- **Body**:
  ```json
  {
    "name": "accessories"
  }
  ```
- **Response (200)**:
  ```json
  {
    "message": "Category removed successfully"
  }
  ```
- **Response (404)**: Category not found

## Favorites

### 10. **Get All Favorites**
- **Method**: `GET`
- **Path**: `/favorites`
- **Headers**: `Authorization: abcd12345`
- **Query Parameters (Optional)**: `?user_id={user_id}`
- **Response (200)**: Array of favorites

### 11. **Add to Favorites**
- **Method**: `POST`
- **Path**: `/favorites`
- **Headers**: `Authorization: abcd12345`
- **Body**:
  ```json
  {
    "user_id": 1,
    "product_id": 5
  }
  ```
- **Response (201)**:
  ```json
  {
    "message": "Product added to favorites",
    "data": {
      "user_id": 1,
      "product_id": 5
    }
  }
  ```

### 12. **Remove from Favorites**
- **Method**: `DELETE`
- **Path**: `/favorites`
- **Headers**: `Authorization: abcd12345`
- **Body**:
  ```json
  {
    "user_id": 1,
    "product_id": 5
  }
  ```
- **Response (200)**:
  ```json
  {
    "message": "Product removed from favorites"
  }
  ```

---

## 🎨 Design Patterns Implemented

| Pattern | Purpose | Location |
|---------|---------|----------|
| **Singleton** | Single database connection instance | `utils/database_connection.py` |
| **Repository** | Abstract data access layer | `repositories/*` |
| **Decorator** | Authentication middleware | `decorators/auth_decorator.py` |
| **Strategy** | Flexible validation strategies | `services/validation_service.py` |
| **Factory** | Centralized entity creation | `services/entity_factory.py` |
| **Service Layer** | Business logic separation | `services/*` |
| **Dependency Injection** | Loose coupling | Throughout application |

## ✅ SOLID Principles

- **Single Responsibility**: Each class has one clear purpose
- **Open/Closed**: Extensible through strategies and factories
- **Liskov Substitution**: Repositories are interchangeable
- **Interface Segregation**: Specific interfaces per domain
- **Dependency Inversion**: Dependencies injected, not hardcoded

## 📊 Improvements Summary

- **44% reduction** in endpoint code
- **100% elimination** of duplicate authentication code
- **Professional architecture** with clear separation of concerns
- **Comprehensive error handling** and logging
- **Standardized responses** across all endpoints
- **Validation strategies** for data integrity

## 📚 Additional Documentation

For a complete analysis of the refactoring process, code smells identified, and detailed explanations of all improvements, please read the **[REFLECTION.md](REFLECTION.md)** file.

## 🧪 Testing

To test the API:

1. Start the application
2. Import the included Insomnia/Postman collection (if available)
3. First, call `/auth` to get your token
4. Use the token in the `Authorization` header for all other requests

## 🔜 Future Enhancements

- Unit and integration tests with pytest
- JWT-based authentication
- PostgreSQL or MongoDB integration
- Docker containerization
- API documentation with Swagger/OpenAPI
- Rate limiting and caching
- CI/CD pipeline

## 👨‍💻 Author

Emmanuel Arenilla Mendoza

---