from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request
from fastapi.responses import JSONResponse
import logging

logger = logging.getLogger(__name__)

class ErrorHandlingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        try:
            response = await call_next(request)
            return response
        except Exception as e:
            content = {"error_code": "Default", "detail": "Сталася внутрішня помилка сервера."}

            if hasattr(e, "error_code"):
                content = {"error_code": e.error_code, "detail": str(e)}

            logger.error(f"Помилка під час обробки запиту {request.url}: {e}", exc_info=True)
            return JSONResponse(
                status_code=500,
                content=content
            )