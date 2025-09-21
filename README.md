# Django Healthcare Backend

A comprehensive Django REST API backend for managing patients, doctors, and their relationships in a healthcare system.

## Features

- **JWT Authentication** with registration and login
- **Patient Management** with full CRUD operations
- **Doctor Management** with full CRUD operations  
- **Patient-Doctor Mappings** with proper relationships
- **PostgreSQL Integration** with Django ORM
- **Error Handling** and validation throughout
- **Security** with proper authentication and user-specific data access
- **API Documentation** with Swagger UI
- **Comprehensive Testing** with unit tests
- **Production Ready** with Docker support

## Project Structure

```
healthcare_backend/
├── manage.py
├── requirements.txt
├── requirements-prod.txt
├── .env
├── Dockerfile
├── docker-compose.yml
├── healthcare_backend/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── middleware.py
├── authentication/
│   ├── __init__.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── apps.py
│   ├── permissions.py
│   └── tests.py
├── patients/
│   ├── __init__.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── apps.py
│   ├── permissions.py
│   └── tests.py
├── doctors/
│   ├── __init__.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   ├── apps.py
│   ├── permissions.py
│   └── tests.py
└── mappings/
    ├── __init__.py
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── apps.py
    ├── permissions.py
    └── tests.py
```

## Setup Instructions

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd healthcare_backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

5. **Set up PostgreSQL database**
   - Create a PostgreSQL database named `healthcare_db`
   - Update the database credentials in `.env`

6. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

8. **Run development server**
   ```bash
   python manage.py runserver
   ```

### Docker Deployment

1. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

2. **Run migrations in container**
   ```bash
   docker-compose exec web python manage.py migrate
   ```

3. **Create superuser in container**
   ```bash
   docker-compose exec web python manage.py createsuperuser
   ```

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register a new user
- `POST /api/auth/login/` - Login user

### Patients
- `POST /api/patients/` - Create a new patient
- `GET /api/patients/list/` - List all patients for authenticated user
- `GET /api/patients/{id}/` - Get patient details
- `PUT /api/patients/{id}/update/` - Update patient
- `DELETE /api/patients/{id}/delete/` - Delete patient

### Doctors
- `POST /api/doctors/` - Create a new doctor
- `GET /api/doctors/list/` - List all doctors
- `GET /api/doctors/{id}/` - Get doctor details
- `PUT /api/doctors/{id}/update/` - Update doctor
- `DELETE /api/doctors/{id}/delete/` - Delete doctor

### Mappings
- `POST /api/mappings/` - Create patient-doctor mapping
- `GET /api/mappings/list/` - List all mappings for authenticated user
- `GET /api/mappings/{patient_id}/` - Get doctors for a specific patient
- `DELETE /api/mappings/{id}/delete/` - Remove mapping

### API Documentation
- `GET /api/schema/` - OpenAPI schema
- `GET /api/docs/` - Swagger UI documentation

## Testing

Run the test suite:
```bash
python manage.py test
```

## Environment Variables

Create a `.env` file with the following variables:

```env
SECRET_KEY=your-super-secret-key-here
DEBUG=True
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

## API Usage Examples

### Register User
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "securepassword123",
    "password_confirm": "securepassword123"
  }'
```

### Login User
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "securepassword123"
  }'
```

### Create Patient (with JWT token)
```bash
curl -X POST http://localhost:8000/api/patients/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your_access_token>" \
  -d '{
    "name": "Jane Smith",
    "email": "jane@example.com",
    "phone": "+1234567890",
    "date_of_birth": "1990-05-15",
    "gender": "F",
    "address": "123 Main St, City",
    "medical_history": "No known allergies"
  }'
```

## Security Features

- JWT-based authentication
- User-specific data access
- Password validation
- CORS configuration
- Input validation and sanitization
- Error handling middleware

## Production Deployment

For production deployment:

1. Set `DEBUG=False` in environment variables
2. Use a production database
3. Configure proper CORS origins
4. Use HTTPS
5. Set up proper logging
6. Use environment-specific settings

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is licensed under the MIT License.

