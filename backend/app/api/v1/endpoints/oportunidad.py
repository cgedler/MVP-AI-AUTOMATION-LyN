"""
@brief Expone los endpoints HTTP asociados a oportunidad.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.oportunidad import (
    EvaluacionOportunidad,
    EvaluacionOportunidadResponse,
    NotificacionCreate,
    NotificacionAutomaticaRequest,
    NotificacionResponse,
    OportunidadCreate,
    OportunidadResponse,
    OportunidadUpdate,
)
from app.services.oportunidad_service import OportunidadService

router = APIRouter()
service = OportunidadService()


@router.post(
    "/evaluar",
    response_model=EvaluacionOportunidadResponse,
)
def evaluar_oportunidad(
    data: EvaluacionOportunidad,
):
    """
    @brief Evalúa oportunidad.
    @param data Datos de entrada de la operación.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.evaluar_oportunidad(data)


@router.post(
    "/",
    response_model=OportunidadResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_oportunidad(
    data: OportunidadCreate,
    db: Session = Depends(get_db),
):
    """
    @brief Crea oportunidad.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.crear_oportunidad(db, data)


@router.get("/", response_model=list[OportunidadResponse])
def listar_oportunidades(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    """
    @brief Lista oportunidades.
    @param skip Cantidad de registros que se omiten al consultar.
    @param limit Cantidad máxima de registros a devolver.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.listar_oportunidades(db, skip=skip, limit=limit)


@router.get("/{id_oportunidad}", response_model=OportunidadResponse)
def obtener_oportunidad(
    id_oportunidad: UUID,
    db: Session = Depends(get_db),
):
    """
    @brief Obtiene oportunidad.
    @param id_oportunidad Identificador único de oportunidad.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.obtener_oportunidad(db, id_oportunidad)


@router.patch("/{id_oportunidad}", response_model=OportunidadResponse)
def actualizar_oportunidad(
    id_oportunidad: UUID,
    data: OportunidadUpdate,
    db: Session = Depends(get_db),
):
    """
    @brief Actualiza oportunidad.
    @param id_oportunidad Identificador único de oportunidad.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.actualizar_oportunidad(db, id_oportunidad, data)


@router.post(
    "/{id_oportunidad}/clasificar",
    response_model=OportunidadResponse,
)
def clasificar_oportunidad(
    id_oportunidad: UUID,
    db: Session = Depends(get_db),
):
    """
    @brief Clasifica oportunidad.
    @param id_oportunidad Identificador único de oportunidad.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.clasificar_oportunidad(db, id_oportunidad)


@router.post(
    "/notificaciones",
    response_model=NotificacionResponse,
    status_code=status.HTTP_201_CREATED,
)
def registrar_notificacion(
    data: NotificacionCreate,
    db: Session = Depends(get_db),
):
    """
    @brief Registra notificacion.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.registrar_notificacion(db, data)


@router.post(
    "/{id_oportunidad}/notificaciones/automatica",
    response_model=NotificacionResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_notificacion_automatica(
    id_oportunidad: UUID,
    data: NotificacionAutomaticaRequest | None = None,
    db: Session = Depends(get_db),
):
    """
    @brief Crea notificacion automatica.
    @param id_oportunidad Identificador único de oportunidad.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.crear_notificacion_automatica(db, id_oportunidad, data)
