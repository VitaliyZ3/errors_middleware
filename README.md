# Errors

A FastAPI application demonstrating structured error handling with custom exceptions and middleware.

## Structure

```
src/
├── main.py          # FastAPI app, routes
├── exception.py     # Custom exception classes
├── middleware.py    # Error handling middleware
└── posts/
    ├── routes.py    # Posts router
    ├── services.py  # Posts business logic
    └── exception.py # Posts-specific exceptions
```

## Features

- Custom exception classes with `error_code` attributes
- `ErrorHandlingMiddleware` catches unhandled exceptions and returns structured JSON error responses
- `/withdraw` endpoint demonstrating `InsufficientFundsError` and `AmountCantBeZeroError`
- `/posts` endpoint with external HTTP data fetching

## Running

```bash
uvicorn src.main:app --reload
```

## Error Response Format

```json
{
  "error_code": "INSUFFICIENT_FUNDS",
  "detail": "..."
}
```
