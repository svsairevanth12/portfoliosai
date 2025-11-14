# Sample Documentation

## API Reference

### Endpoints

#### GET /api/users
Returns a list of all users in the system.

**Parameters:**
- `page` (optional): Page number for pagination
- `limit` (optional): Number of results per page

**Response:**
```json
{
  "data": [
    {
      "id": "user_1",
      "name": "John Doe",
      "email": "john@example.com"
    }
  ],
  "total": 100
}
```

#### POST /api/users
Create a new user.

**Request Body:**
```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "password": "secure_password"
}
```

**Response:**
```json
{
  "id": "user_2",
  "name": "Jane Doe",
  "email": "jane@example.com"
}
```

## Authentication

All API requests require an Authorization header with a valid JWT token.

```
Authorization: Bearer <your_token_here>
```

## Error Handling

The API returns standard HTTP status codes:
- 200: Success
- 400: Bad Request
- 401: Unauthorized
- 404: Not Found
- 500: Internal Server Error
