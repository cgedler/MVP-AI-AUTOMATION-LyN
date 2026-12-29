"""
@brief Expone los endpoints HTTP asociados a documento.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.documento import (
    DatoDocumentoCreate,
    DatoDocumentoResponse,
    DocumentoCreate,
    DocumentoResponse,
    DocumentoUpdate,
)
from app.services.documento_service import DocumentoService

router = APIRouter()
service = DocumentoService()


@router.post(
    "/",
    response_model=DocumentoResponse,
    status_code=status.HTTP_201_CREATED,
)
def crear_documento(
    data: DocumentoCreate,
    db: Session = Depends(get_db),
):
    """
    @brief Crea documento.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.crear_documento(db, data)


@router.get("/", response_model=list[DocumentoResponse])
def listar_documentos(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    """
    @brief Lista documentos.
    @param skip Cantidad de registros que se omiten al consultar.
    @param limit Cantidad máxima de registros a devolver.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.listar_documentos(db, skip=skip, limit=limit)


@router.get("/{id_documento}", response_model=DocumentoResponse)
def obtener_documento(
    id_documento: UUID,
    db: Session = Depends(get_db),
):
    """
    @brief Obtiene documento.
    @param id_documento Identificador único de documento.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.obtener_documento(db, id_documento)


@router.patch("/{id_documento}", response_model=DocumentoResponse)
def actualizar_documento(
    id_documento: UUID,
    data: DocumentoUpdate,
    db: Session = Depends(get_db),
):
    """
    @brief Actualiza documento.
    @param id_documento Identificador único de documento.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.actualizar_documento(db, id_documento, data)


@router.delete("/{id_documento}", response_model=DocumentoResponse)
def eliminar_documento(
    id_documento: UUID,
    db: Session = Depends(get_db),
):
    """
    @brief Elimina documento.
    @param id_documento Identificador único de documento.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.eliminar_documento(db, id_documento)


@router.post(
    "/datos",
    response_model=DatoDocumentoResponse,
    status_code=status.HTTP_201_CREATED,
)
def registrar_datos_documento(
    data: DatoDocumentoCreate,
    db: Session = Depends(get_db),
):
    """
    @brief Registra datos documento.
    @param data Datos de entrada de la operación.
    @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
    @return Resultado devuelto por la operación.
    @author Christopher Gedler
    @version 1.0
    """
    return service.registrar_datos_documento(db, data)
