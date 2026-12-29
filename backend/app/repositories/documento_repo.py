"""
@brief Define repositorios de acceso a datos para documento.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.repositories.base import BaseRepository
from app.models.documento import DatoDocumento, Documento
from app.schemas.documento import DocumentoCreate, DocumentoUpdate


class DocumentoRepository(BaseRepository[Documento, DocumentoCreate, DocumentoUpdate]):
    """
    @brief Proporciona operaciones de persistencia para Documento.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de DocumentoRepository.
        """
        super().__init__(Documento)

    # Métodos personalizados exclusivos de Documento
    def get_by_hash(self, db: Session, hash_archivo: str) -> Documento | None:
        """
        @brief Obtiene by hash.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param hash_archivo Huella del archivo utilizada como criterio de búsqueda.
        @return Resultado de tipo Documento | None.
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(Documento).where(Documento.hash_archivo == hash_archivo)
        return db.scalar(stmt)

    def get_by_proyecto(self, db: Session, id_proyecto: UUID) -> list[Documento]:
        """
        @brief Obtiene by proyecto.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_proyecto Identificador único de proyecto.
        @return Resultado de tipo list[Documento].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(Documento).where(Documento.id_proyecto == id_proyecto)
        return list(db.scalars(stmt).all())

    def get_by_oportunidad(self, db: Session, id_oportunidad: UUID) -> list[Documento]:
        """
        @brief Obtiene by oportunidad.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_oportunidad Identificador único de oportunidad.
        @return Resultado de tipo list[Documento].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(Documento).where(Documento.id_oportunidad == id_oportunidad)
        return list(db.scalars(stmt).all())

    def get_by_estado(self, db: Session, estado_procesamiento: str) -> list[Documento]:
        """
        @brief Obtiene by estado.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param estado_procesamiento Valor asociado a estado procesamiento.
        @return Resultado de tipo list[Documento].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(Documento).where(
            Documento.estado_procesamiento == estado_procesamiento
        )
        return list(db.scalars(stmt).all())

    def get_dato_documento(
        self, db: Session, id_documento: UUID
    ) -> DatoDocumento | None:
        """
        @brief Obtiene dato documento.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_documento Identificador único de documento.
        @return Resultado de tipo DatoDocumento | None.
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(DatoDocumento).where(DatoDocumento.id_documento == id_documento)
        return db.scalar(stmt)
