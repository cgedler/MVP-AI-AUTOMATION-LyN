"""
@brief Expone los endpoints HTTP asociados a contacto.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.services.contacto_service import ContactoService
from app.schemas.contacto import (
    ContactoCreate,
    ContactoUpdate,
    ContactoResponse,
    ProspectoCreate,
    ProspectoResponse,
    ClienteCreate,
    ClienteResponse,
    InteraccionCreate,
    InteraccionResponse,
)

router = APIRouter()
service = ContactoService()


@router.post("/", response_model=ContactoResponse, status_code=status.HTTP_201_CREATED)
def crear_contacto(data: ContactoCreate, db: Session = Depends(get_db)):
    """
    @brief Crea contacto.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.crear_contacto(db, data)


@router.get("/", response_model=list[ContactoResponse])
def listar_contactos(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    """
    @brief Lista contactos.
    @param skip Cantidad de registros que se omiten al consultar.
    @param limit Cantidad máxima de registros a devolver.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.listar_contactos(db, skip=skip, limit=limit)


@router.get("/{id_contacto}", response_model=ContactoResponse)
def obtener_contacto(id_contacto: UUID, db: Session = Depends(get_db)):
    """
    @brief Obtiene contacto.
    @param id_contacto Identificador único de contacto.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.obtener_contacto(db, id_contacto)


@router.patch("/{id_contacto}", response_model=ContactoResponse)
def actualizar_contacto(
    id_contacto: UUID, data: ContactoUpdate, db: Session = Depends(get_db)
):
    """
    @brief Actualiza contacto.
    @param id_contacto Identificador único de contacto.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.actualizar_contacto(db, id_contacto, data)


@router.post(
    "/prospectos", response_model=ProspectoResponse, status_code=status.HTTP_201_CREATED
)
def crear_prospecto(data: ProspectoCreate, db: Session = Depends(get_db)):
    """
    @brief Crea prospecto.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.registrar_prospecto(db, data)


@router.post(
    "/clientes", response_model=ClienteResponse, status_code=status.HTTP_201_CREATED
)
def crear_cliente(data: ClienteCreate, db: Session = Depends(get_db)):
    """
    @brief Crea cliente.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.convertir_a_cliente(db, data)


@router.post(
    "/interacciones",
    response_model=InteraccionResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_interaccion(data: InteraccionCreate, db: Session = Depends(get_db)):
    """
    @brief Crea interaccion.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.registrar_interaccion(db, data)
