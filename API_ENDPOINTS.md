# API Endpoints Documentation

## Base URL
```
http://localhost:8000/api/v1/
```

## Authentication Endpoints

### 1. Get Access and Refresh Tokens
- **Endpoint**: `POST /token/`
- **Authentication**: None
- **Description**: Obtain JWT access and refresh tokens
- **Request Body**:
  ```json
  {
    "username": "admin",
    "password": "password123"
  }
  ```
- **Response**:
  ```json
  {
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }
  ```

### 2. Refresh Access Token
- **Endpoint**: `POST /token/refresh/`
- **Authentication**: None
- **Description**: Get a new access token using refresh token
- **Request Body**:
  ```json
  {
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }
  ```
- **Response**:
  ```json
  {
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }
  ```

## User Endpoints

### 1. List All Users (Admin/Librarian)
- **Endpoint**: `GET /users/`
- **Authentication**: JWT Token
- **Query Parameters**:
  - `search`: Search by username or email
  - `ordering`: Order by field (e.g., `-created_at`)
- **Response**: List of user objects

### 2. Create User (Register)
- **Endpoint**: `POST /users/`
- **Authentication**: None
- **Description**: Register a new user
- **Request Body**:
  ```json
  {
    "username": "john_doe",
    "email": "john@example.com",
    "password": "securepass123",
    "password_confirm": "securepass123",
    "first_name": "John",
    "last_name": "Doe",
    "role": "member",
    "phone": "+1234567890",
    "address": "123 Main St, City"
  }
  ```
- **Response**: Created user object with ID

### 3. Get User Details
- **Endpoint**: `GET /users/{id}/`
- **Authentication**: JWT Token
- **Response**: User object

### 4. Update User (Partial)
- **Endpoint**: `PATCH /users/{id}/`
- **Authentication**: JWT Token
- **Description**: Update user profile
- **Request Body** (all fields optional):
  ```json
  {
    "email": "newemail@example.com",
    "phone": "+9876543210",
    "address": "456 Oak Ave, City"
  }
  ```

### 5. Delete User
- **Endpoint**: `DELETE /users/{id}/`
- **Authentication**: JWT Token
- **Permission**: Only admin or user themselves

### 6. Get Current User Profile
- **Endpoint**: `GET /users/me/`
- **Authentication**: JWT Token
- **Response**: Current authenticated user object

### 7. Change User Role (Admin only)
- **Endpoint**: `POST /users/{id}/change_role/`
- **Authentication**: JWT Token
- **Permission**: Admin only
- **Request Body**:
  ```json
  {
    "role": "librarian"
  }
  ```
- **Valid Roles**: `admin`, `librarian`, `member`

## Library Endpoints

### 1. List All Libraries
- **Endpoint**: `GET /library/`
- **Authentication**: JWT Token
- **Query Parameters**:
  - `search`: Search by name
  - `ordering`: Order by field (e.g., `name`, `-created_at`)
- **Response**: List of library objects

### 2. Create Library (Admin/Librarian)
- **Endpoint**: `POST /library/`
- **Authentication**: JWT Token
- **Request Body**:
  ```json
  {
    "name": "Central Library",
    "description": "Main branch of city library",
    "address": "123 Library Street, City, State 12345",
    "phone": "+1234567890",
    "email": "central@library.com",
    "opening_hours": "9 AM - 9 PM Mon-Fri, 10 AM - 6 PM Sat-Sun"
  }
  ```

### 3. Get Library Details
- **Endpoint**: `GET /library/{id}/`
- **Authentication**: JWT Token
- **Response**: Library object with related books count

### 4. Update Library
- **Endpoint**: `PATCH /library/{id}/`
- **Authentication**: JWT Token
- **Permission**: Admin/Librarian
- **Request Body**: (all fields optional)

### 5. Delete Library
- **Endpoint**: `DELETE /library/{id}/`
- **Authentication**: JWT Token
- **Permission**: Admin only

## Book Endpoints

### 1. List All Books
- **Endpoint**: `GET /books/`
- **Authentication**: JWT Token
- **Query Parameters**:
  - `search`: Search by title, author, or ISBN
  - `category`: Filter by category
  - `is_available`: Filter by availability (true/false)
  - `library`: Filter by library ID
  - `ordering`: Order by field (e.g., `title`, `-published_year`)
- **Response**: Paginated list of books

### 2. Create Book (Admin/Librarian)
- **Endpoint**: `POST /books/`
- **Authentication**: JWT Token
- **Content-Type**: `multipart/form-data`
- **Request Body**:
  ```json
  {
    "library": 1,
    "title": "Django for Beginners",
    "author": "William Vincent",
    "isbn": "978-1-9516600-00-0",
    "description": "Learn Django web framework...",
    "category": "science",
    "published_year": 2023,
    "total_copies": 5,
    "cover_image": "<file>"
  }
  ```
- **Categories**: `fiction`, `non-fiction`, `science`, `history`, `biography`, `mystery`, `romance`, `other`

### 3. Get Book Details
- **Endpoint**: `GET /books/{id}/`
- **Authentication**: JWT Token
- **Response**: Book object with library details

### 4. Update Book
- **Endpoint**: `PATCH /books/{id}/`
- **Authentication**: JWT Token
- **Permission**: Admin/Librarian

### 5. Delete Book
- **Endpoint**: `DELETE /books/{id}/`
- **Authentication**: JWT Token
- **Permission**: Admin/Librarian

### 6. Get Available Books
- **Endpoint**: `GET /books/available_books/`
- **Authentication**: JWT Token
- **Response**: List of available books

### 7. Get Books by Category
- **Endpoint**: `GET /books/by_category/?category=science`
- **Authentication**: JWT Token
- **Query Parameters**:
  - `category`: Required category filter
- **Response**: List of books in specified category

### 8. Mark Book Available
- **Endpoint**: `POST /books/{id}/mark_available/`
- **Authentication**: JWT Token
- **Permission**: Admin/Librarian

### 9. Mark Book Unavailable
- **Endpoint**: `POST /books/{id}/mark_unavailable/`
- **Authentication**: JWT Token
- **Permission**: Admin/Librarian

## Book Rental Endpoints

### 1. List All Rentals (Admin view all, Member view own)
- **Endpoint**: `GET /rentals/`
- **Authentication**: JWT Token
- **Query Parameters**:
  - `status`: Filter by status (`active`, `returned`, `overdue`)
  - `ordering`: Order by field

### 2. Rent a Book
- **Endpoint**: `POST /rentals/`
- **Authentication**: JWT Token
- **Request Body**:
  ```json
  {
    "book": 1,
    "notes": "Research project - Need by Friday"
  }
  ```
- **Response**: Rental object with due date (14 days from rental date)

### 3. Get Rental Details
- **Endpoint**: `GET /rentals/{id}/`
- **Authentication**: JWT Token
- **Response**: Rental object with fine calculation

### 4. Get My Rentals
- **Endpoint**: `GET /rentals/my_rentals/`
- **Authentication**: JWT Token
- **Description**: Get all rentals for current user
- **Response**: List of rental objects

### 5. Get Active Rentals
- **Endpoint**: `GET /rentals/active_rentals/`
- **Authentication**: JWT Token
- **Permission**: Admin/Librarian
- **Response**: List of currently active rentals

### 6. Get Overdue Rentals
- **Endpoint**: `GET /rentals/overdue_rentals/`
- **Authentication**: JWT Token
- **Permission**: Admin/Librarian
- **Response**: List of overdue rentals with calculated fines

### 7. Return a Book
- **Endpoint**: `POST /rentals/{id}/return_book/`
- **Authentication**: JWT Token
- **Request Body**:
  ```json
  {
    "notes": "Book returned in excellent condition"
  }
  ```
- **Response**: Updated rental object with return date
- **Effect**: Increases book available copies, sets status to 'returned'

### 8. Pay Fine
- **Endpoint**: `POST /rentals/{id}/pay_fine/`
- **Authentication**: JWT Token
- **Request Body**:
  ```json
  {
    "amount": 25.50
  }
  ```
- **Response**: Updated rental object with reduced fine
- **Note**: Amount must be positive and ≤ current fine_amount

## Response Format

### Success Response
```json
{
  "id": 1,
  "field1": "value1",
  "field2": "value2"
}
```

### Error Response
```json
{
  "detail": "Error message here"
}
```

### Validation Error Response
```json
{
  "field_name": ["Error message for this field"]
}
```

### Paginated Response
```json
{
  "count": 100,
  "next": "http://localhost:8000/api/v1/books/?page=2",
  "previous": null,
  "results": [
    { "id": 1, "title": "Book 1" },
    { "id": 2, "title": "Book 2" }
  ]
}
```

## HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created successfully |
| 204 | No Content - Successful deletion |
| 400 | Bad Request - Invalid input data |
| 401 | Unauthorized - Invalid or missing token |
| 403 | Forbidden - Insufficient permissions |
| 404 | Not Found - Resource not found |
| 500 | Internal Server Error |

## Example Workflows

### Workflow 1: User Registration and Book Rental

1. **Register user**:
   ```bash
   POST /users/
   {
     "username": "newuser",
     "email": "user@example.com",
     "password": "pass123",
     "password_confirm": "pass123"
   }
   ```

2. **Get token**:
   ```bash
   POST /token/
   {
     "username": "newuser",
     "password": "pass123"
   }
   ```

3. **Get available books**:
   ```bash
   GET /books/available_books/
   Authorization: Bearer <access_token>
   ```

4. **Rent a book**:
   ```bash
   POST /rentals/
   Authorization: Bearer <access_token>
   {
     "book": 1
   }
   ```

5. **View my rentals**:
   ```bash
   GET /rentals/my_rentals/
   Authorization: Bearer <access_token>
   ```

### Workflow 2: Admin Managing Books

1. **Get token (admin)**:
   ```bash
   POST /token/
   {
     "username": "admin",
     "password": "password"
   }
   ```

2. **Create library**:
   ```bash
   POST /library/
   Authorization: Bearer <admin_token>
   {
     "name": "Central Library",
     "address": "123 Library St"
   }
   ```

3. **Add books to library**:
   ```bash
   POST /books/
   Authorization: Bearer <admin_token>
   {
     "library": 1,
     "title": "Django Pro",
     "author": "Expert Author",
     "isbn": "1234567890"
   }
   ```

4. **View all rentals**:
   ```bash
   GET /rentals/
   Authorization: Bearer <admin_token>
   ```

## Testing with cURL

```bash
# Get token
curl -X POST http://localhost:8000/api/v1/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "password"}'

# Get books with token
curl -X GET http://localhost:8000/api/v1/books/ \
  -H "Authorization: Bearer <access_token>"

# Create rental
curl -X POST http://localhost:8000/api/v1/rentals/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"book": 1, "notes": "For research"}'
```

## Testing with Postman

1. Set up environment variable `base_url = http://localhost:8000/api/v1`
2. Set up environment variable `token = <access_token>`
3. Use `{{base_url}}` and `{{token}}` in requests
4. Set Authorization header: `Bearer {{token}}`
