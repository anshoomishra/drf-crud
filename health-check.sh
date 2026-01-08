#!/bin/bash

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "======================================"
echo "DRF CRUD Application - Health Check"
echo "======================================"
echo ""

# Check if Docker is installed
echo -e "${YELLOW}Checking Docker installation...${NC}"
if ! command -v docker &> /dev/null; then
    echo -e "${RED}Docker is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Docker is installed${NC}"
echo ""

# Check if Docker Compose is installed
echo -e "${YELLOW}Checking Docker Compose installation...${NC}"
if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}Docker Compose is not installed${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Docker Compose is installed${NC}"
echo ""

# Check if containers are running
echo -e "${YELLOW}Checking Docker services...${NC}"
if docker-compose ps | grep -q "db.*postgres"; then
    echo -e "${GREEN}✓ PostgreSQL container is running${NC}"
else
    echo -e "${RED}✗ PostgreSQL container is NOT running${NC}"
fi

if docker-compose ps | grep -q "redis"; then
    echo -e "${GREEN}✓ Redis container is running${NC}"
else
    echo -e "${RED}✗ Redis container is NOT running${NC}"
fi

if docker-compose ps | grep -q "web.*gunicorn"; then
    echo -e "${GREEN}✓ Web application container is running${NC}"
else
    echo -e "${RED}✗ Web application container is NOT running${NC}"
fi

if docker-compose ps | grep -q "nginx"; then
    echo -e "${GREEN}✓ Nginx container is running${NC}"
else
    echo -e "${RED}✗ Nginx container is NOT running${NC}"
fi

echo ""

# Check API endpoints
echo -e "${YELLOW}Checking API endpoints...${NC}"

# Check main API endpoint
if curl -s http://localhost:8000 > /dev/null; then
    echo -e "${GREEN}✓ API is responding on http://localhost:8000${NC}"
else
    echo -e "${RED}✗ API is NOT responding on http://localhost:8000${NC}"
fi

# Check admin endpoint
if curl -s http://localhost:8000/admin > /dev/null; then
    echo -e "${GREEN}✓ Admin panel is accessible${NC}"
else
    echo -e "${RED}✗ Admin panel is NOT accessible${NC}"
fi

# Check docs endpoint
if curl -s http://localhost:8000/api/v1/docs/ > /dev/null; then
    echo -e "${GREEN}✓ API documentation is accessible${NC}"
else
    echo -e "${RED}✗ API documentation is NOT accessible${NC}"
fi

# Check token endpoint
TOKEN_RESPONSE=$(curl -s -X POST http://localhost:8000/api/v1/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}')

if echo "$TOKEN_RESPONSE" | grep -q "access"; then
    echo -e "${GREEN}✓ Authentication endpoint is working${NC}"
    echo "  Sample token response: $(echo "$TOKEN_RESPONSE" | grep -o '"access":"[^"]*' | head -c 50)..."
else
    echo -e "${YELLOW}⚠ Authentication may not be working (admin user might not exist)${NC}"
fi

echo ""
echo -e "${YELLOW}API Endpoints:${NC}"
echo "  Main API: http://localhost:8000"
echo "  Admin Panel: http://localhost:8000/admin"
echo "  Swagger Docs: http://localhost:8000/api/v1/docs/"
echo "  ReDoc: http://localhost:8000/api/v1/redoc/"
echo ""

echo -e "${YELLOW}Quick Commands:${NC}"
echo "  View logs: docker-compose logs -f"
echo "  Django shell: docker-compose exec web python manage.py shell"
echo "  Migrate: docker-compose exec web python manage.py migrate"
echo "  Superuser: docker-compose exec web python manage.py createsuperuser"
echo ""

echo -e "${GREEN}Health check complete!${NC}"
