from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.core.logger import logger


def register_exception_handlers(app: FastAPI):
    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception):
        logger.exception(str(exc))
        return JSONResponse(status_code=500, content={'detail': str(exc)})