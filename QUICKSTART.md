# Quick Start Guide

## Prerequisites
- Docker and Docker Compose installed on your machine
- Git installed

## Quick Start with Docker Compose (5 minutes)

### Step 1: Clone/Setup the Project
```bash
cd drf-crud
```

### Step 2: Create Environment File
```bash
cp .env.example .env
```

### Step 3: Start the Application
```bash
docker-compose up -d
```

The application will be available in a few moments...

### Step 4: Check Services are Running
```bash
docker-compose ps
```

You should see all services running:
- db (PostgreSQL)
- redis (Redis cache)
- web (Django app)
- nginx (Web server)
- celery (Task worker)
- celery-beat (Scheduler)

### Step 5: Access the Application

**API**: http://localhost:8000
**Admin Panel**: http://localhost:8000/admin
**API Documentation (Swagger)**: http://localhost:8000/api/v1/docs/
**API Documentation (ReDoc)**: http://localhost:8000/api/v1/redoc/

**Admin Credentials** (from .env):
- Username: `admin`
- Password: `admin123` (default, change in production)

## Test the API

### 1. Get Authentication Token
```bash
curl -X POST http://localhost:8000/api/v1/token/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "password": "admin123"
  }'
```

You'll get back something like:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### 2. Create a Library
```bash
curl -X POST http://localhost:8000/api/v1/library/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your-access-token>" \
  -d '{
    "name": "Central Library",
    "description": "Main city library",
    "address": "123 Library Street, City",
    "phone": "+1234567890",
    "email": "library@example.com"
  }'
```

### 3. Create a Book
```bash
curl -X POST http://localhost:8000/api/v1/books/ \
  -H "Authorization: Bearer <your-access-token>" \
  -F "library=1" \
  -F "title=Django for Beginners" \
  -F "author=William Vincent" \
  -F "isbn=978-1-9516600-00-0" \
  -F "category=science" \
  -F "published_year=2023" \
  -F "total_copies=5"
```

### 4. Register a New User
```bash
curl -X POST http://localhost:8000/api/v1/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "securepass123",
    "password_confirm": "securepass123",
    "first_name": "John",
    "last_name": "Doe",
    "role": "member"
  }'
```

### 5. Rent a Book (with user token)
```bash
curl -X POST http://localhost:8000/api/v1/rentals/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <user-access-token>" \
  -d '{
    "book": 1,
    "notes": "Need for research project"
  }'
```

### 6. Return a Book
```bash
curl -X POST http://localhost:8000/api/v1/rentals/1/return_book/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <user-access-token>" \
  -d '{
    "notes": "Returned in good condition"
  }'
```

## Common Commands

### View Logs
```bash
# All services
docker-compose logs -f

# Only web service
docker-compose logs -f web

# Only database
docker-compose logs -f db
```

### Access Django Shell
```bash
docker-compose exec web python manage.py shell
```

### Run Database Migrations
```bash
docker-compose exec web python manage.py migrate
```

### Create Admin User
```bash
docker-compose exec web python manage.py createsuperuser
```

### Collect Static Files
```bash
docker-compose exec web python manage.py collectstatic --noinput
```

### Access Database
```bash
docker-compose exec db psql -U postgres -d drf_crud_db
```

### Stop All Services
```bash
docker-compose down
```

### Remove All Data (including database)
```bash
docker-compose down -v
```

### Rebuild Images
```bash
docker-compose down
docker-compose build
docker-compose up -d
```

## Using Make (if installed)
```bash
# See all available commands
make help

# Start services
make up

# Stop services
make down

# View logs
make logs

# Run migrations
make migrate

# Create superuser
make createsuperuser

# Access shell
make shell
```

## Troubleshooting

### Port Already in Use
If port 8000 or 5432 is already in use:
```bash
# Change ports in docker-compose.yml or .env
# OR kill the process using the port

# On Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# On Linux/Mac
lsof -i :8000
kill -9 <PID>
```

### Database Connection Error
```bash
# Restart database service
docker-compose restart db

# Check database logs
docker-compose logs db
```

### Migrations Failed
```bash
# Reset migrations (WARNING: deletes all data)
docker-compose down -v
docker-compose up -d
docker-compose exec web python manage.py migrate
```

### Static Files Not Loading
```bash
# Collect static files
docker-compose exec web python manage.py collectstatic --noinput

# Check permissions
docker-compose exec web ls -la staticfiles/
```

## Next Steps

1. Read the full [README.md](README.md) for detailed documentation
2. Check [API_ENDPOINTS.md](API_ENDPOINTS.md) for complete API reference
3. Visit http://localhost:8000/admin to manage data through the admin panel
4. Visit http://localhost:8000/api/v1/docs/ for interactive API documentation

## Project Structure
```
drf-crud/
├── config/              # Django settings
├── apps/                # Django applications
│   ├── users/          # User management
│   ├── library/        # Library management
│   ├── books/          # Book management
│   └── rentals/        # Book rental management
├── docker-compose.yml  # Container orchestration
├── Dockerfile         # Docker image
├── requirements.txt   # Dependencies
├── .env              # Environment variables
└── README.md         # Full documentation
```

## Support

For issues or questions:
1. Check the logs: `docker-compose logs web`
2. Check [README.md](README.md) troubleshooting section
3. Check [API_ENDPOINTS.md](API_ENDPOINTS.md) for API reference

Happy coding! 🚀
