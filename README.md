# Django REST Framework CRUD Application with Docker

A comprehensive Django REST Framework application for managing a library system with book rentals, JWT authentication, and role-based authorization.

## Features

- **User Management**: Admin, Librarian, and Member roles with JWT authentication
- **Library Management**: Multiple libraries with location tracking
- **Book Management**: Complete CRUD operations for books with categories and inventory tracking
- **Book Rental System**: Rent books with automatic fine calculation for overdue returns
- **JWT Authentication & Authorization**: Secure API endpoints with token-based authentication
- **Role-Based Access Control**: Different permissions for admin, librarian, and member roles
- **Docker & Docker Compose**: Complete containerization with PostgreSQL, Redis, and Nginx
- **Celery Integration**: Async tasks and scheduled jobs support
- **API Documentation**: Swagger UI and ReDoc documentation
- **CORS Support**: Cross-origin resource sharing configuration

## Project Structure

```
drf-crud/
├── config/                 # Django configuration
│   ├── settings.py        # Main settings
│   ├── urls.py           # URL routing
│   └── wsgi.py           # WSGI configuration
├── apps/                  # Django applications
│   ├── users/            # User management app
│   ├── library/          # Library management app
│   ├── books/            # Book management app
│   └── rentals/          # Book rental management app
├── Dockerfile            # Docker container configuration
├── docker-compose.yml    # Docker Compose orchestration
├── nginx.conf           # Nginx reverse proxy configuration
├── requirements.txt     # Python dependencies
├── manage.py           # Django management script
├── .env               # Environment variables
└── README.md          # This file
```

## Prerequisites

- Docker and Docker Compose installed
- Python 3.11+ (if running locally)
- PostgreSQL 15 (if not using Docker)
- Redis (if not using Docker)

## Installation & Setup

### Using Docker Compose (Recommended)

1. **Clone the repository**:
```bash
git clone <repository-url>
cd drf-crud
```

2. **Create environment file**:
```bash
cp .env.example .env
```

3. **Update .env file** with your settings (optional):
```bash
# Edit .env file with your configuration
nano .env
```

4. **Build and start the containers**:
```bash
docker-compose up -d
```

The application will be available at:
- **API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/api/v1/docs/
- **Admin Panel**: http://localhost:8000/admin/

### Manual Installation (Local Development)

1. **Create virtual environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Create .env file**:
```bash
cp .env.example .env
```

4. **Update database configuration** in .env:
```
DB_HOST=localhost
DB_NAME=drf_crud_db
DB_USER=postgres
DB_PASSWORD=postgres
```

5. **Run migrations**:
```bash
python manage.py migrate
```

6. **Create superuser**:
```bash
python manage.py createsuperuser
```

7. **Run development server**:
```bash
python manage.py runserver
```

## API Documentation

### Authentication

#### Get Token Pair
```bash
POST /api/v1/token/
Content-Type: application/json

{
  "username": "admin",
  "password": "password123"
}
```

Response:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

#### Refresh Token
```bash
POST /api/v1/token/refresh/
Content-Type: application/json

{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### User Endpoints

#### Register User
```bash
POST /api/v1/users/
Content-Type: application/json

{
  "username": "newuser",
  "email": "user@example.com",
  "password": "securepass123",
  "password_confirm": "securepass123",
  "first_name": "John",
  "last_name": "Doe",
  "role": "member",
  "phone": "+1234567890",
  "address": "123 Main St"
}
```

#### Get Current User
```bash
GET /api/v1/users/me/
Authorization: Bearer <access_token>
```

#### List Users
```bash
GET /api/v1/users/
Authorization: Bearer <access_token>
```

#### Change User Role (Admin only)
```bash
POST /api/v1/users/{id}/change_role/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "role": "librarian"
}
```

### Library Endpoints

#### Create Library
```bash
POST /api/v1/library/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "name": "Central Library",
  "description": "Main library branch",
  "address": "123 Library Street",
  "phone": "+1234567890",
  "email": "library@example.com",
  "opening_hours": "9 AM - 9 PM"
}
```

#### List Libraries
```bash
GET /api/v1/library/
Authorization: Bearer <access_token>
```

#### Get Library Details
```bash
GET /api/v1/library/{id}/
Authorization: Bearer <access_token>
```

### Book Endpoints

#### Create Book
```bash
POST /api/v1/books/
Authorization: Bearer <access_token>
Content-Type: multipart/form-data

- library: 1
- title: "Django for Beginners"
- author: "William Vincent"
- isbn: "978-1-9516600-00-0"
- category: "science"
- published_year: 2023
- total_copies: 5
- cover_image: <file>
```

#### List Books
```bash
GET /api/v1/books/
Authorization: Bearer <access_token>
```

#### Search & Filter Books
```bash
GET /api/v1/books/?search=Django&category=science&is_available=true
Authorization: Bearer <access_token>
```

#### Get Available Books
```bash
GET /api/v1/books/available_books/
Authorization: Bearer <access_token>
```

#### Get Books by Category
```bash
GET /api/v1/books/by_category/?category=science
Authorization: Bearer <access_token>
```

### Rental Endpoints

#### Rent a Book
```bash
POST /api/v1/rentals/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "book": 1,
  "notes": "Need for research"
}
```

#### Get My Rentals
```bash
GET /api/v1/rentals/my_rentals/
Authorization: Bearer <access_token>
```

#### Get Active Rentals
```bash
GET /api/v1/rentals/active_rentals/
Authorization: Bearer <access_token>
```

#### Get Overdue Rentals
```bash
GET /api/v1/rentals/overdue_rentals/
Authorization: Bearer <access_token>
```

#### Return a Book
```bash
POST /api/v1/rentals/{id}/return_book/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "notes": "Book returned in good condition"
}
```

#### Pay Fine
```bash
POST /api/v1/rentals/{id}/pay_fine/
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "amount": 50.00
}
```

## Docker Compose Services

### Services Included

1. **PostgreSQL (db)**: Database service
2. **Redis (redis)**: Cache and message broker
3. **Django Web (web)**: Main application server
4. **Celery Worker (celery)**: Async task processing
5. **Celery Beat (celery-beat)**: Scheduled task scheduler
6. **Nginx (nginx)**: Reverse proxy and web server

### Common Docker Commands

```bash
# Start all services
docker-compose up -d

# Stop all services
docker-compose down

# View logs
docker-compose logs -f web

# Run migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser

# Collect static files
docker-compose exec web python manage.py collectstatic

# Run shell
docker-compose exec web python manage.py shell

# Access PostgreSQL
docker-compose exec db psql -U postgres -d drf_crud_db
```

## Environment Variables

Key environment variables in `.env`:

| Variable | Description | Default |
|----------|-------------|---------|
| `DEBUG` | Django debug mode | `True` |
| `SECRET_KEY` | Django secret key | `django-insecure-...` |
| `DB_NAME` | PostgreSQL database name | `drf_crud_db` |
| `DB_USER` | PostgreSQL username | `postgres` |
| `DB_PASSWORD` | PostgreSQL password | `postgres` |
| `DB_HOST` | Database host | `db` |
| `DB_PORT` | Database port | `5432` |
| `REDIS_URL` | Redis connection string | `redis://redis:6379/0` |
| `CORS_ALLOWED_ORIGINS` | Allowed CORS origins | `http://localhost:3000` |

## User Roles

### Admin
- Full access to all endpoints
- Manage users and their roles
- Create and manage libraries
- View all rentals and fine details

### Librarian
- Can manage books and libraries
- View all rentals
- Monitor overdue books and fines

### Member
- Can view available books
- Rent and return books
- View their own rental history
- Pay fines

## Database Models

### User
- Custom user model with role-based access
- Fields: username, email, password, role, phone, address

### Library
- Library information and contact details
- Fields: name, description, address, phone, email, opening_hours

### Book
- Book details with inventory tracking
- Fields: title, author, isbn, category, published_year, total_copies, available_copies

### BookRental
- Rental records with automatic fine calculation
- Fields: book, user, rental_date, due_date, return_date, status, fine_amount

## Authentication & Authorization

The API uses JWT (JSON Web Tokens) for authentication:

1. **Obtain Token**: Send credentials to `/api/v1/token/`
2. **Use Token**: Include in request header: `Authorization: Bearer <token>`
3. **Refresh Token**: Use refresh token at `/api/v1/token/refresh/`
4. **Role-Based Access**: Different endpoints require different roles

## Troubleshooting

### Database Connection Error
```bash
# Check database is running
docker-compose ps

# Check database logs
docker-compose logs db
```

### Static Files Not Loading
```bash
# Collect static files
docker-compose exec web python manage.py collectstatic --noinput
```

### Migration Issues
```bash
# Run migrations
docker-compose exec web python manage.py migrate

# Check migration status
docker-compose exec web python manage.py showmigrations
```

### Container Won't Start
```bash
# Check logs
docker-compose logs web

# Rebuild image
docker-compose up -d --build
```

## Production Deployment

### Security Checklist

- [ ] Change `SECRET_KEY` in `.env`
- [ ] Set `DEBUG=False`
- [ ] Update `ALLOWED_HOSTS`
- [ ] Configure HTTPS (SSL/TLS)
- [ ] Update database credentials
- [ ] Set strong passwords
- [ ] Configure email settings
- [ ] Enable CSRF protection
- [ ] Review CORS settings
- [ ] Use environment variables for sensitive data
- [ ] Regular database backups
- [ ] Monitor logs and errors

### Nginx HTTPS Configuration

Uncomment and update the HTTPS section in `nginx.conf`:

```nginx
server {
    listen 443 ssl http2;
    server_name your-domain.com;
    
    ssl_certificate /etc/nginx/ssl/cert.pem;
    ssl_certificate_key /etc/nginx/ssl/key.pem;
    # ... rest of configuration
}
```

## API Documentation

Interactive API documentation is available at:
- **Swagger UI**: http://localhost:8000/api/v1/docs/
- **ReDoc**: http://localhost:8000/api/v1/redoc/

## Support & Contributing

For issues, bug reports, or feature requests, please create an issue in the repository.

## License

This project is licensed under the MIT License - see the LICENSE file for details.
