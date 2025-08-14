# Django Subscription Service API

A RESTful API for managing user subscriptions to different plans and features, built with Django and Django REST Framework.

## 🚀 Features

- **User Subscription Management**: Create, list, and manage user subscriptions
- **Plan Management**: Support for different subscription plans with multiple features
- **Feature-based Plans**: Each plan can have multiple features
- **Query Optimization**: Optimized database queries to prevent N+1 problems
- **Authentication**: JWT/Token-based authentication for secure API access
- **Comprehensive Testing**: Full test coverage with unit tests
- **API Documentation**: Well-documented REST endpoints

## 📋 API Endpoints

| Method | Endpoint | Description | Authentication |
|--------|----------|-------------|----------------|
| `GET` | `/api/subscriptions/` | List user's subscriptions | Required |
| `POST` | `/api/subscriptions/` | Create new subscription | Required |
| `PATCH` | `/api/subscriptions/{id}/change-plan/` | Change subscription plan | Required |
| `PATCH` | `/api/subscriptions/{id}/deactivate/` | Deactivate subscription | Required |

## 🏗️ Project Structure

```
subs_service/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── subs_service/          # Main project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── app/                   # Subscription app
    ├── __init__.py
    ├── models.py          # Feature, Plan, Subscription models
    ├── views.py           # API views
    ├── serializers.py     # DRF serializers
    ├── tests.py           # Unit tests
    └── migrations/
        └── __init__.py
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8+
- pip
- Virtual environment (recommended)

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/django-subscription-service.git
cd django-subscription-service
```

### 2. Create Virtual Environment
```bash
python -m venv env

# Activate virtual environment
# Windows:
env\Scripts\activate
# Linux/Mac:
source env/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Setup
```bash
# Create and apply migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

### 5. Run Development Server
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/`

## 📊 Database Models

### Feature Model
```python
class Feature(models.Model):
    name = models.CharField(max_length=100)
```

### Plan Model
```python
class Plan(models.Model):
    name = models.CharField(max_length=100)
    features = models.ManyToManyField(Feature, related_name='plans')
```

### Subscription Model
```python
class Subscription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='subscriptions')
    plan = models.ForeignKey(Plan, on_delete=models.CASCADE, related_name='subscriptions')
    start_date = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
```

## 🔧 API Usage Examples

### Authentication
All endpoints require authentication. Include the token in the Authorization header:
```bash
Authorization: Bearer YOUR_TOKEN_HERE
```

### Create a Subscription
```bash
POST /api/subscriptions/
Content-Type: application/json

{
    "plan": 1
}
```

**Response:**
```json
{
    "id": 1,
    "start_date": "2025-08-15T10:30:00Z",
    "is_active": true,
    "plan": {
        "id": 1,
        "name": "Basic Plan",
        "features": [
            {"id": 1, "name": "Feature 1"},
            {"id": 2, "name": "Feature 2"}
        ]
    }
}
```

### List User Subscriptions
```bash
GET /api/subscriptions/
```

**Response:**
```json
[
    {
        "id": 1,
        "start_date": "2025-08-15T10:30:00Z",
        "is_active": true,
        "plan": {
            "id": 1,
            "name": "Basic Plan",
            "features": [
                {"id": 1, "name": "Feature 1"},
                {"id": 2, "name": "Feature 2"}
            ]
        }
    }
]
```

### Change Subscription Plan
```bash
PATCH /api/subscriptions/1/change-plan/
Content-Type: application/json

{
    "plan_id": 2
}
```

### Deactivate Subscription
```bash
PATCH /api/subscriptions/1/deactivate/
```

**Response:**
```json
{
    "message": "Subscription deactivated successfully"
}
```

## 🧪 Running Tests

Run the complete test suite:
```bash
python manage.py test
```

Run specific test cases:
```bash
# Test specific app
python manage.py test app

# Test specific file
python manage.py test app.tests.SubscriptionAPITestCase

# Test with coverage
pip install coverage
coverage run manage.py test
coverage report
coverage html
```

### Test Coverage
The project includes comprehensive tests for:
- ✅ Subscription creation
- ✅ Plan changes
- ✅ User subscription listing
- ✅ Query optimization (N+1 prevention)
- ✅ Authentication requirements
- ✅ Nested serializer data

## ⚡ Performance Optimizations

### Query Optimization
The API uses `select_related()` and `prefetch_related()` to optimize database queries:

```python
# Optimized queryset in views
Subscription.objects.filter(user=request.user)\
    .select_related('plan')\
    .prefetch_related('plan__features')
```

### Database Indexing
Key fields are indexed for better query performance:
- User foreign keys
- Plan foreign keys
- Active subscription lookups

## 🔐 Security Features

- **Authentication Required**: All endpoints require user authentication
- **User Isolation**: Users can only access their own subscriptions
- **Input Validation**: Comprehensive input validation using DRF serializers
- **SQL Injection Protection**: Django ORM prevents SQL injection
- **CORS Configuration**: Configurable CORS settings

## 🚀 Deployment

### Environment Variables
Create a `.env` file for production settings:
```env
DEBUG=False
SECRET_KEY=your-secret-key-here
DATABASE_URL=your-database-url
ALLOWED_HOSTS=your-domain.com
```

### Production Settings
Update `settings.py` for production:
```python
# Use environment variables
import os
from decouple import config

DEBUG = config('DEBUG', default=False, cast=bool)
SECRET_KEY = config('SECRET_KEY')
ALLOWED_HOSTS = config('ALLOWED_HOSTS').split(',')
```

### Docker Support (Optional)
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "subs_service.wsgi:application"]
```

## 📝 Development Notes

### Design Decisions
- **No Unique Constraint**: Removed `unique_together` constraint to allow users multiple subscriptions of the same plan
- **Direct URL Configuration**: URLs defined in main project for simpler management
- **Nested Serializers**: Full plan and feature details included in subscription responses
- **Query Optimization**: Implemented to handle large datasets efficiently

### Future Enhancements
- [ ] Subscription expiry dates
- [ ] Payment integration
- [ ] Email notifications
- [ ] Usage tracking
- [ ] Plan recommendations
- [ ] Admin dashboard


**Happy Coding! 🎉**