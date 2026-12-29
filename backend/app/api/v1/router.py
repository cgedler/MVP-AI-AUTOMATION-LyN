"""
@brief Contiene la implementación del módulo router.
@author Christopher Gedler
@version 1.0
"""
from fastapi import APIRouter
from app.api.v1.endpoints import (
    contacto,
    procesamiento,
    oportunidad,
    proyecto,
    documento,
)

api_router = APIRouter()

api_router.include_router(
    contacto.router,
    prefix="/contactos",
    tags=["Contactos, Prospectos y Clientes"],
)
api_router.include_router(
    procesamiento.router,
    prefix="/procesamientos",
    tags=["Procesamiento y Ejecuciones"],
)
api_router.include_router(
    oportunidad.router,
    prefix="/oportunidades",
    tags=["Oportunidades y Notificaciones"],
)
api_router.include_router(
    proyecto.router,
    prefix="/proyectos",
    tags=["Proyectos y Tareas"],
)
api_router.include_router(
    documento.router,
    prefix="/documentos",
    tags=["Documentos y Extraccion"],
)
