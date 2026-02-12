# Backend Requirements for Todo App

## Authentication Endpoints

### POST /auth/login
**Request Body:**
```json
{
  "username": "user@example.com",
  "password": "user_password"
}
```

**Success Response:**
```json
{
  "access_token": "jwt_token_string"
}
```

**Error Response:**
```json
{
  "detail": "error_message"
}
```

### POST /auth/register
**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "user_password",
  "name": "User Name"
}
```

**Success Response:**
- Status 200 with no body content (redirects to login page)

**Error Response:**
```json
{
  "detail": "error_message"
}
```

## Protected Todo Endpoints

All endpoints below require Authorization header:
`Authorization: Bearer {access_token}`

### GET /todos
Returns array of todos for authenticated user

### POST /todos
**Request Body:**
```json
{
  "title": "Todo title",
  "description": "Todo description",
  "completed": false
}
```

### PATCH /todos/{id}/toggle
Toggle completion status of todo

### DELETE /todos/{id}
Delete todo by ID

## Implementation Notes

1. The frontend stores the access_token in localStorage under key 'token'
2. The frontend sends the token in the Authorization header for protected endpoints
3. The backend should implement JWT-based authentication
4. The backend should validate tokens on protected endpoints