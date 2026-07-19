from fastapi.responses import JSONResponse, HTMLResponse
from app.web.endpoints import TEMPLATES
from fastapi import FastAPI, Request, HTTPException
from starlette.exceptions import HTTPException as StarletteHTTPException
from typing import cast
from fastapi.exceptions import RequestValidationError


async def api_exception_handler(
    request: Request,
    exc: Exception
) -> JSONResponse:
    """Обработчик ошибок api"""
    exc = cast(HTTPException, exc)
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail
        }
    )


async def validation_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    """Обработчик ошибок валидации."""
    exc = cast(RequestValidationError, exc)
    errors = '❌ '

    for error in exc.errors():
        errors += error["msg"]

    return JSONResponse(
        status_code=422,
        content={
            "error": errors,
        },
    )



async def http_exception_handler(
    request: Request,
    exc: Exception
) -> HTMLResponse:
    """Обработчик ошибок HTML страниц"""
    exc = cast(StarletteHTTPException, exc)
    return TEMPLATES.TemplateResponse(
        request=request,
        name="error.html",
        context={
            'error': exc.detail,
            "status_code": exc.status_code},
        status_code=exc.status_code,
    )


def register_exception_handlers(app: FastAPI):
    """Регистратор ошибок"""
    app.add_exception_handler(
        HTTPException,
        api_exception_handler,
    )
    app.add_exception_handler(
        RequestValidationError,
        validation_exception_handler,
    )
    app.add_exception_handler(
        StarletteHTTPException,
        http_exception_handler,
    )
