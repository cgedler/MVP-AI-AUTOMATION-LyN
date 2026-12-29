"""
@brief Expone los endpoints HTTP asociados a proyecto.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.proyecto import (
    ProyectoCreate,
    ProyectoResponse,
    ProyectoUpdate,
    TareaCreate,
    TareaResponse,
    TareaUpdate,
)
from app.services.proyecto_service import ProyectoService

router = APIRouter()
service = ProyectoService()


@router.post(
    "/",
    response_model=ProyectoResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_proyecto(
    data: ProyectoCreate,
    db: Session = Depends(get_db),
):
    """
    @brief Crea proyecto.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.crear_proyecto(db, data)


@router.get("/", response_model=list[ProyectoResponse])
def listar_proyectos(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    """
    @brief Lista proyectos.
    @param skip Cantidad de registros que se omiten al consultar.
    @param limit Cantidad máxima de registros a devolver.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.listar_proyectos(db, skip=skip, limit=limit)


@router.get("/{id_proyecto}", response_model=ProyectoResponse)
def obtener_proyecto(
    id_proyecto: UUID,
    db: Session = Depends(get_db),
):
    """
    @brief Obtiene proyecto.
    @param id_proyecto Identificador único de proyecto.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.obtener_proyecto(db, id_proyecto)


@router.patch("/{id_proyecto}", response_model=ProyectoResponse)
def actualizar_proyecto(
    id_proyecto: UUID,
    data: ProyectoUpdate,
    db: Session = Depends(get_db),
):
    """
    @brief Actualiza proyecto.
    @param id_proyecto Identificador único de proyecto.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.actualizar_proyecto(db, id_proyecto, data)


@router.delete("/{id_proyecto}", response_model=ProyectoResponse)
def eliminar_proyecto(
    id_proyecto: UUID,
    db: Session = Depends(get_db),
):
    """
    @brief Elimina proyecto.
    @param id_proyecto Identificador único de proyecto.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.eliminar_proyecto(db, id_proyecto)


@router.post(
    "/tareas",
    response_model=TareaResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_tarea(
    data: TareaCreate,
    db: Session = Depends(get_db),
):
    """
    @brief Crea tarea.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.crear_tarea(db, data)


@router.patch("/tareas/{id_tarea}", response_model=TareaResponse)
def actualizar_tarea(
    id_tarea: UUID,
    data: TareaUpdate,
    db: Session = Depends(get_db),
):
    """
    @brief Actualiza tarea.
    @param id_tarea Identificador único de tarea.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.actualizar_tarea(db, id_tarea, data)
