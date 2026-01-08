# Installation & Deployment Guide

## Table of Contents
1. [System Requirements](#system-requirements)
2. [Local Development Setup](#local-development-setup)
3. [Docker Setup](#docker-setup)
4. [Production Deployment](#production-deployment)
5. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Minimum Requirements
- **CPU**: 2 cores
- **RAM**: 2 GB
- **Disk**: 5 GB (10 GB recommended)
- **OS**: Linux, macOS, Windows 10+

### Required Software

#### For Docker Deployment (Recommended)
- Docker 20.10+
- Docker Compose 1.29+

#### For Local Development
- Python 3.11+
- PostgreSQL 12+
- Redis 5+
- pip (Python package manager)

#### Optional
- Make (for convenient commands)
- curl or Postman (for API testing)

### Verify Installation
```bash
# Check Python
python --version

# Check Docker
docker --version
docker-compose --version

# Check Make (optional)
make --version
```

---

## Local Development Setup

### Step 1: Clone/Setup Repository
```bash
cd drf-crud
```

### Step 2: Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On Linux/macOS
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Create Environment File
```bash
cp .env.example .env
```

### Step 5: Configure Database
Edit `.env` file:
```
DB_NAME=drf_crud_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

**Note**: Ensure PostgreSQL is running on your machine

### Step 6: Run Migrations
```bash
python manage.py migrate
```

### Step 7: Create Superuser
```bash
python manage.py createsuperuser
```

### Step 8: Create Test Data (Optional)
```bash
python manage.py shell
```

Then in the shell:
```python
from apps.library.models import Library
from apps.books.models import Book
from apps.users.models import User

# Create a library
lib = Library.objects.create(
    name="Central Library",
    address="123 Main St",
    description="Main library branch"
)

# Create a book
book = Book.objects.create(
    library=lib,
    title="Django for Beginners",
    author="William Vincent",
    isbn="978-1-9516600-00-0",
    category="science",
    published_year=2023,
    total_copies=5
)
book.available_copies = 5
book.save()

print("Test data created!")
```

### Step 9: Collect Static Files
```bash
python manage.py collectstatic
```

### Step 10: Run Development Server
```bash
python manage.py runserver
```

Access the application at: http://localhost:8000

---

## Docker Setup

### Step 1: Install Docker & Docker Compose

#### Windows
1. Download [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop)
2. Run installer and follow instructions
3. Restart your computer

#### macOS
```bash
brew install docker docker-compose
```

#### Linux
```bash
# Ubuntu/Debian
sudo apt-get install docker.io docker-compose

# Enable Docker service
sudo systemctl start docker
sudo usermod -aG docker $USER
```

### Step 2: Navigate to Project
```bash
cd drf-crud
```

### Step 3: Create Environment File
```bash
cp .env.example .env
```

### Step 4: Build Docker Images
```bash
docker-compose build
```

This may take 5-10 minutes the first time.

### Step 5: Start Services
```bash
docker-compose up -d
```

### Step 6: Verify Services Are Running
```bash
docker-compose ps
```

All services should show "Up" status.

### Step 7: Create Superuser (First Time Only)
```bash
docker-compose exec web python manage.py createsuperuser
```

### Step 8: Access the Application
- **Main API**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
- **API Docs (Swagger)**: http://localhost:8000/api/v1/docs/
- **API Docs (ReDoc)**: http://localhost:8000/api/v1/redoc/

### Common Docker Commands

```bash
# View logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f web

# Run commands in container
docker-compose exec web python manage.py migrate
docker-compose exec web python manage.py shell

# Stop services
docker-compose down

# Stop and remove volumes (careful - deletes data!)
docker-compose down -v

# Restart services
docker-compose restart

# Rebuild images
docker-compose build --no-cache
docker-compose up -d
```

### Using Makefile
```bash
make up              # Start services
make down            # Stop services
make logs            # View logs
make migrate         # Run migrations
make createsuperuser # Create admin
make shell           # Access Django shell
```

---

## Production Deployment

### Prerequisites
- Server with Docker installed (Ubuntu 20.04+ recommended)
- Domain name
- SSL certificate (Let's Encrypt recommended)
- Email service for sending notifications

### Step 1: Prepare Production Environment

Create `.env.production` with secure values:
```
DEBUG=False
SECRET_KEY=<generate-strong-random-key>
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DB_NAME=drf_crud_db_prod
DB_USER=postgres
DB_PASSWORD=<strong-password>
DB_HOST=db
DB_PORT=5432
REDIS_URL=redis://redis:6379/0
CORS_ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

Generate secure secret key:
```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

### Step 2: Deploy to Server

#### Option A: Manual Deployment
```bash
# SSH into your server
ssh user@your-server.com

# Clone repository
git clone <your-repo-url>
cd drf-crud

# Copy production env file
cp .env.production .env

# Build and start services
docker-compose -f docker-compose.yml up -d

# Run migrations
docker-compose exec web python manage.py migrate

# Collect static files
docker-compose exec web python manage.py collectstatic --noinput

# Create superuser
docker-compose exec web python manage.py createsuperuser
```

#### Option B: Using Docker Hub (Recommended)
```bash
# Build and push image
docker build -t username/drf-crud:latest .
docker push username/drf-crud:latest

# On server, pull and run
docker pull username/drf-crud:latest
docker-compose up -d
```

### Step 3: Configure Nginx for HTTPS

Update `nginx.conf`:
```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;
    
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
    
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;
    
    # ... rest of configuration
}
```

### Step 4: Set Up SSL Certificate

Using Let's Encrypt with Certbot:
```bash
# Install Certbot
sudo apt-get install certbot python3-certbot-nginx

# Get certificate
sudo certbot certonly --standalone -d yourdomain.com -d www.yourdomain.com

# Auto-renew
sudo systemctl enable certbot.timer
sudo systemctl start certbot.timer
```

### Step 5: Configure Monitoring & Logging

```bash
# Check service health
docker-compose ps

# View logs
docker-compose logs -f

# Setup log rotation
sudo tee /etc/docker/daemon.json > /dev/null <<EOF
{
  "log-driver": "json-file",
  "log-opts": {
    "max-size": "10m",
    "max-file": "3"
  }
}
EOF

sudo systemctl restart docker
```

### Step 6: Setup Backups

Create backup script (`backup.sh`):
```bash
#!/bin/bash

BACKUP_DIR="/backups"
DATE=$(date +%Y%m%d_%H%M%S)

# Backup database
docker-compose exec -T db pg_dump -U postgres drf_crud_db | \
    gzip > "$BACKUP_DIR/db_backup_$DATE.sql.gz"

# Backup media files
tar -czf "$BACKUP_DIR/media_backup_$DATE.tar.gz" media/

# Keep only last 7 days
find $BACKUP_DIR -type f -mtime +7 -delete

echo "Backup completed: $DATE"
```

Schedule with cron:
```bash
# Run backup daily at 2 AM
crontab -e

# Add line:
0 2 * * * /path/to/backup.sh
```

### Step 7: Monitor Application

#### Health Check Endpoint
```bash
curl https://yourdomain.com/health/
```

#### Monitor Logs
```bash
docker-compose logs -f --tail=100 web
```

#### Monitor Resources
```bash
# Check CPU/Memory
docker stats

# Check disk space
df -h

# Check database
docker-compose exec db psql -U postgres -d drf_crud_db -c "\du"
```

### Step 8: Update Application

```bash
# Pull latest changes
git pull origin main

# Rebuild Docker image
docker-compose build

# Stop old services
docker-compose down

# Start new services
docker-compose up -d

# Run migrations if needed
docker-compose exec web python manage.py migrate

# Restart web service only
docker-compose restart web
```

---

## Troubleshooting

### Installation Issues

#### Python Version Mismatch
```bash
# Check Python version
python --version

# Should be 3.11 or higher
# If not, install Python 3.11:
sudo apt-get install python3.11 python3.11-venv
```

#### PostgreSQL Connection Error
```bash
# Check if PostgreSQL is running
psql --version

# On macOS
brew services start postgresql

# On Linux
sudo systemctl start postgresql

# Test connection
psql -U postgres
```

#### Redis Connection Error
```bash
# Check if Redis is running
redis-cli ping

# If not installed, install it:
# macOS: brew install redis
# Linux: sudo apt-get install redis-server
# Then start: redis-server
```

### Docker Issues

#### Docker Service Not Running
```bash
# macOS
open --application Docker

# Linux
sudo systemctl start docker

# Windows
# Start Docker Desktop from Start menu
```

#### Out of Disk Space
```bash
# Clean up Docker
docker system prune -a

# Remove old volumes
docker volume prune

# Check space
df -h
```

#### Container Won't Start
```bash
# Check logs
docker-compose logs web

# Rebuild everything
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

### Application Issues

#### Database Migration Errors
```bash
# Reset migrations (WARNING: deletes data)
docker-compose down -v
docker-compose up -d
docker-compose exec web python manage.py migrate

# Or rollback specific migration
docker-compose exec web python manage.py migrate appname 0001_initial
```

#### Static Files Not Loading
```bash
# Collect static files
docker-compose exec web python manage.py collectstatic --noinput

# Check permissions
docker-compose exec web ls -la staticfiles/

# Clear cache
docker-compose exec redis redis-cli FLUSHALL
```

#### Admin Panel Login Issues
```bash
# Reset admin password
docker-compose exec web python manage.py changepassword admin

# Or create new superuser
docker-compose exec web python manage.py createsuperuser
```

### Performance Issues

#### Slow Queries
```bash
# Enable query logging in settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'django.db.backends': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    },
}
```

#### High Memory Usage
```bash
# Check what's using memory
docker stats

# Increase memory limit in docker-compose.yml
# Add: mem_limit: 2g
```

#### Database Size Growing
```bash
# Check database size
docker-compose exec db psql -U postgres -d drf_crud_db \
    -c "SELECT pg_size_pretty(pg_database_size('drf_crud_db'));"

# Analyze tables
docker-compose exec db psql -U postgres -d drf_crud_db -c "ANALYZE;"
```

---

## Success Indicators

After successful setup, you should be able to:

✅ Access http://localhost:8000 (or your domain)
✅ Login to admin at http://localhost:8000/admin
✅ See API docs at http://localhost:8000/api/v1/docs/
✅ Get JWT token from `/api/v1/token/`
✅ Create users, libraries, books, and rentals via API
✅ See all services running: `docker-compose ps`
✅ View logs without errors: `docker-compose logs web`

## Next Steps

1. Read [QUICKSTART.md](QUICKSTART.md) for API testing
2. Review [API_ENDPOINTS.md](API_ENDPOINTS.md) for endpoint reference
3. Check [README.md](README.md) for full documentation
4. Set up monitoring and alerts
5. Configure email notifications
6. Set up automated backups
7. Plan for scaling (load balancing, caching, etc.)

---

**Last Updated**: January 2026
**Version**: 1.0.0
