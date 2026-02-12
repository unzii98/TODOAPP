# Todo API with JWT Authentication

This is a clean FastAPI Todo backend with JWT authentication featuring:

- Swagger UI showing AUTH endpoints as normal API endpoints (not only the global Authorize popup)
- Auth endpoints appearing UNDER the "Todos" section in Swagger
- JWT authentication for protected endpoints
- Simple in-memory storage

## Features

### AUTH endpoints (tag: Todos):
- POST /auth/register
- POST /auth/login
Both return a JWT access token.

### TODOS endpoints (protected with JWT):
- GET /todos
- POST /todos
- PUT /todos/{todo_id}
- DELETE /todos/{todo_id}

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
# Copy the example environment file
cp .env.example .env

# Edit the .env file to set your JWT secret
```

3. Run the application:
```bash
python main.py
```

Or using uvicorn directly:
```bash
uvicorn main:app --reload
```

## Usage

1. Register a new user using POST /auth/register
2. Login using POST /auth/login to get your JWT token
3. Use the JWT token in the Authorization header (Bearer token) for protected endpoints
4. Access the Todo endpoints with your authenticated token

The API will be available at http://localhost:8000, and the documentation at http://localhost:8000/docs