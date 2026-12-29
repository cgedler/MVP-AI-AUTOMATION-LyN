"""
@brief Inicializa y configura la aplicación FastAPI.
@author Christopher Gedler
@version 1.0
"""
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from app.api.v1.router import api_router
from app.core.exceptions import (
    ApplicationError,
    ConflictError,
    NotFoundError,
    ValidationError,
)

app = FastAPI(
    title="MVP AI Automation LyN",
    version="1.0.0",
    description="API de gestión comercial, proyectos y procesamiento automatizado de documentos.",
)

app.include_router(api_router, prefix="/api/v1")


@app.exception_handler(IntegrityError)
async def integrity_error_handler(
    request: Request,
    exc: IntegrityError,
):
    """
    @brief Construye la respuesta JSON correspondiente al error gestionado.
    @param request Objeto de petición asociado a la operación.
    @param exc Excepción que originó la respuesta.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    del request, exc
    return JSONResponse(
        status_code=409,
        content={"detail": "Conflicto de integridad o registro duplicado."},
    )


@app.exception_handler(NotFoundError)
async def not_found_handler(
    request: Request,
    exc: NotFoundError,
):
    """
    @brief Construye la respuesta JSON correspondiente al error gestionado.
    @param request Objeto de petición asociado a la operación.
    @param exc Excepción que originó la respuesta.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    del request
    return JSONResponse(status_code=404, content={"detail": exc.detail})


@app.exception_handler(ConflictError)
async def conflict_handler(
    request: Request,
    exc: ConflictError,
):
    """
    @brief Construye la respuesta JSON correspondiente al error gestionado.
    @param request Objeto de petición asociado a la operación.
    @param exc Excepción que originó la respuesta.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    del request
    return JSONResponse(status_code=409, content={"detail": exc.detail})


@app.exception_handler(ValidationError)
async def validation_handler(
    request: Request,
    exc: ValidationError,
):
    """
    @brief Construye la respuesta JSON correspondiente al error gestionado.
    @param request Objeto de petición asociado a la operación.
    @param exc Excepción que originó la respuesta.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    del request
    return JSONResponse(status_code=422, content={"detail": exc.detail})


@app.exception_handler(ApplicationError)
async def application_error_handler(
    request: Request,
    exc: ApplicationError,
):
    """
    @brief Construye la respuesta JSON correspondiente al error gestionado.
    @param request Objeto de petición asociado a la operación.
    @param exc Excepción que originó la respuesta.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    del request
    return JSONResponse(status_code=400, content={"detail": exc.detail})


@app.get("/health", tags=["Sistema"])
def health_check():
    """
    @brief Devuelve el estado operativo básico de la aplicación.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return {"status": "ok"}
