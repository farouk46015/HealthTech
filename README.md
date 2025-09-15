# Patients Management System

A full-stack application for patient management with a Django backend API and Next.js frontend.

## Project Overview

This application consists of:

- **Backend**: Django REST API for patient data management
- **Frontend**: Next.js application for the user interface
- **Database**: PostgreSQL for data storage
- **Cache**: Redis for caching and session management
- **Proxy**: Nginx for production deployment
- **Logging**: Logstash for centralized logging

## Prerequisites

- Docker and Docker Compose
- Git

## Project Structure

```
patients/
├── client/                 # Next.js frontend application
├── compose/                # Docker configuration files
│   ├── django/             # Django Dockerfile
│   ├── logstash/           # Logstash configuration
│   └── nginx/              # Nginx configuration
├── config/                 # Django project configuration
├── patients/               # Django app for patient management
├── utils/                  # Utility functions
├── local.yml               # Docker Compose for development
└── production.yml          # Docker Compose for production
```

## Docker Setup

The application is containerized using Docker and orchestrated with Docker Compose. There are two main configuration files:

- `local.yml`: For development environment
- `production.yml`: For production deployment

### Container Services

1. **Django**: Backend API service
2. **Next.js**: Frontend service
3. **PostgreSQL**: Database service
4. **Redis**: Cache service
5. **Nginx**: Web server (production only)
6. **Logstash**: Logging service (production only)

## Running the Application

### Development Environment

To run the application in development mode:

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd patients/server
   ```

2. Create a `.env` file based on the example:
   ```bash
   cp .env.example .env
   ```

3. Start the development environment:
   ```bash
   docker compose -f local.yml up
   ```

This will start:
- Django development server on port 8000
- Next.js development server with hot reloading on port 3000
- PostgreSQL on port 5432
- Redis on port 6380

Access the applications at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/api/
- Django Admin: http://localhost:8000/admin/

### Production Deployment

For production deployment:

1. Set up SSL certificates:
   ```bash
   # Generate self-signed certificates for testing (replace with real certificates for production)
   mkdir -p compose/nginx/ssl
   openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
     -keyout compose/nginx/ssl/server.key \
     -out compose/nginx/ssl/server.crt
   ```

2. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with production settings
   ```

3. Start the production environment:
   ```bash
   docker compose -f production.yml up -d
   ```

4. Collect static files:
   ```bash
   docker compose -f production.yml exec django python manage.py collectstatic --no-input
   ```

This will start:
- Django with Gunicorn on port 8000 (internal)
- Next.js in production mode on port 3000 (internal)
- Nginx on ports 80 and 443
- PostgreSQL on port 5432 (internal)
- Redis on port 6379 (internal)
- Logstash for logging

Access the application at:
- https://your-domain.com (redirects from http to https)

## Development vs Production

### Development Mode

- Django runs with the development server
- Next.js runs with hot reloading enabled
- Source maps are available for debugging
- Volume mounts for live code editing

### Production Mode

- Django runs with Gunicorn for better performance
- Next.js runs in production mode with optimized builds
- Nginx handles SSL termination and serves as a reverse proxy
- Health checks for all services
- Centralized logging with Logstash

## Troubleshooting

### Common Issues

1. **Port conflicts**:
   - If ports are already in use, modify the port mappings in the Docker Compose files

2. **Database connection issues**:
   - Ensure PostgreSQL is running: `docker compose -f local.yml ps`
   - Check database credentials in the `.env` file

3. **Next.js build errors**:
   - Check for syntax errors in the client code
   - Ensure all dependencies are installed: `docker compose -f local.yml exec nextjs npm install`

4. **SSL certificate issues**:
   - For production, ensure valid SSL certificates are in place
   - For development/testing, you can use self-signed certificates

### Viewing Logs

```bash
# Development logs
docker compose -f local.yml logs -f

# Production logs
docker compose -f production.yml logs -f

# Specific service logs (e.g., django)
docker compose -f production.yml logs -f django
```

## API Documentation

The API documentation is available at:
- Development: http://localhost:8000/api/docs/
- Production: https://your-domain.com/api/docs/

## License

[Your license information here]