@echo off
REM Colors not supported in batch, so using simple text

echo.
echo ======================================
echo DRF CRUD Application - Health Check
echo ======================================
echo.

echo Checking Docker installation...
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Docker is not installed
    exit /b 1
)
echo [OK] Docker is installed
echo.

echo Checking Docker Compose installation...
docker-compose --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Docker Compose is not installed
    exit /b 1
)
echo [OK] Docker Compose is installed
echo.

echo Checking Docker services...
docker-compose ps | findstr "db" >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] PostgreSQL container is running
) else (
    echo [FAIL] PostgreSQL container is NOT running
)

docker-compose ps | findstr "redis" >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Redis container is running
) else (
    echo [FAIL] Redis container is NOT running
)

docker-compose ps | findstr "web" >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Web application container is running
) else (
    echo [FAIL] Web application container is NOT running
)

docker-compose ps | findstr "nginx" >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Nginx container is running
) else (
    echo [FAIL] Nginx container is NOT running
)

echo.
echo Checking API endpoints...

echo Testing http://localhost:8000
curl -s http://localhost:8000 >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] API is responding
) else (
    echo [FAIL] API is NOT responding
)

echo Testing http://localhost:8000/admin
curl -s http://localhost:8000/admin >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Admin panel is accessible
) else (
    echo [FAIL] Admin panel is NOT accessible
)

echo Testing http://localhost:8000/api/v1/docs/
curl -s http://localhost:8000/api/v1/docs/ >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] API documentation is accessible
) else (
    echo [FAIL] API documentation is NOT accessible
)

echo.
echo API Endpoints:
echo   Main API: http://localhost:8000
echo   Admin Panel: http://localhost:8000/admin
echo   Swagger Docs: http://localhost:8000/api/v1/docs/
echo   ReDoc: http://localhost:8000/api/v1/redoc/
echo.

echo Quick Commands:
echo   View logs: docker-compose logs -f
echo   Django shell: docker-compose exec web python manage.py shell
echo   Migrate: docker-compose exec web python manage.py migrate
echo   Superuser: docker-compose exec web python manage.py createsuperuser
echo.

echo Health check complete!
pause
