"""
@brief Expone los endpoints HTTP asociados a procesamiento.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.services.procesamiento_service import ProcesamientoService
from app.schemas.procesamiento import (
    SolicitudCreate,
    SolicitudResponse,
    SolicitudUpdate,
    EjecucionCreate,
    EjecucionResponse,
    EjecucionUpdate,
)

router = APIRouter()
service = ProcesamientoService()


@router.post(
    "/solicitudes",
    response_model=SolicitudResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_solicitud(data: SolicitudCreate, db: Session = Depends(get_db)):
    """
    @brief Crea solicitud.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.registrar_solicitud(db, data)


@router.get("/solicitudes/{id_solicitud}", response_model=SolicitudResponse)
def obtener_solicitud(id_solicitud: UUID, db: Session = Depends(get_db)):
    """
    @brief Obtiene solicitud.
    @param id_solicitud Identificador único de solicitud.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.obtener_solicitud(db, id_solicitud)


@router.get("/solicitudes", response_model=list[SolicitudResponse])
def listar_solicitudes(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    """
    @brief Lista solicitudes.
    @param skip Cantidad de registros que se omiten al consultar.
    @param limit Cantidad máxima de registros a devolver.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.listar_solicitudes(db, skip=skip, limit=limit)


@router.patch("/solicitudes/{id_solicitud}", response_model=SolicitudResponse)
def actualizar_solicitud(
    id_solicitud: UUID,
    data: SolicitudUpdate,
    db: Session = Depends(get_db),
):
    """
    @brief Actualiza solicitud.
    @param id_solicitud Identificador único de solicitud.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.actualizar_solicitud(db, id_solicitud, data)


@router.post(
    "/ejecuciones",
    response_model=EjecucionResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_ejecucion(data: EjecucionCreate, db: Session = Depends(get_db)):
    """
    @brief Crea ejecucion.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.registrar_ejecucion(db, data)


@router.get("/ejecuciones", response_model=list[EjecucionResponse])
def listar_ejecuciones(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    """
    @brief Lista las ejecuciones de procesamiento registradas.
    @param skip Cantidad de registros que se omiten al consultar.
    @param limit Cantidad máxima de registros a devolver.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.listar_ejecuciones(db, skip=skip, limit=limit)


@router.patch("/ejecuciones/{id_ejecucion}", response_model=EjecucionResponse)
def actualizar_ejecucion(
    id_ejecucion: UUID,
    data: EjecucionUpdate,
    db: Session = Depends(get_db),
):
    """
    @brief Actualiza ejecucion.
    @param id_ejecucion Identificador único de ejecucion.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.actualizar_ejecucion(db, id_ejecucion, data)
