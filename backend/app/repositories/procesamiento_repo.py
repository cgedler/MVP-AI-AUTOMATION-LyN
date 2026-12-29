"""
@brief Define repositorios de acceso a datos para procesamiento.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.procesamiento import (
    RegistroEjecucion,
    SolicitudProcesamiento,
)
from app.repositories.base import BaseRepository
from app.schemas.procesamiento import (
    EjecucionCreate,
    EjecucionUpdate,
    SolicitudCreate,
    SolicitudUpdate,
)


class SolicitudProcesamientoRepository(
    BaseRepository[
        SolicitudProcesamiento,
        SolicitudCreate,
        SolicitudUpdate,
    ]
):
    """
    @brief Proporciona operaciones de persistencia para SolicitudProcesamiento.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de SolicitudProcesamientoRepository.
        """
        super().__init__(SolicitudProcesamiento)

    def get_by_evento_externo(
        self, db: Session, evento_externo_id: str
    ) -> SolicitudProcesamiento | None:
        """
        @brief Obtiene by evento externo.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param evento_externo_id Identificador del evento externo recibido.
        @return Resultado de tipo SolicitudProcesamiento | None.
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(SolicitudProcesamiento).where(
            SolicitudProcesamiento.evento_externo_id == evento_externo_id
        )
        return db.scalar(stmt)

    def get_by_estado(self, db: Session, estado: str) -> list[SolicitudProcesamiento]:
        """
        @brief Obtiene by estado.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param estado Estado utilizado como criterio de búsqueda o modificación.
        @return Resultado de tipo list[SolicitudProcesamiento].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(SolicitudProcesamiento).where(
            SolicitudProcesamiento.estado == estado
        )
        return list(db.scalars(stmt).all())

    def get_by_evento_externo_id(
        self, db: Session, evento_externo_id: str
    ) -> SolicitudProcesamiento | None:
        """
        @brief Obtiene by evento externo id.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param evento_externo_id Identificador del evento externo recibido.
        @return Resultado de tipo SolicitudProcesamiento | None.
        @author Christopher Gedler
        @version 1.0
        """
        return self.get_by_evento_externo(db, evento_externo_id)


class ProcesamientoRepository(SolicitudProcesamientoRepository):
    """
    @brief Proporciona operaciones de persistencia para Procesamiento.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class RegistroEjecucionRepository(
    BaseRepository[
        RegistroEjecucion,
        EjecucionCreate,
        EjecucionUpdate,
    ]
):
    """
    @brief Proporciona operaciones de persistencia para RegistroEjecucion.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de RegistroEjecucionRepository.
        """
        super().__init__(RegistroEjecucion)

    def get_by_solicitud(
        self, db: Session, id_solicitud: UUID
    ) -> list[RegistroEjecucion]:
        """
        @brief Obtiene by solicitud.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_solicitud Identificador único de solicitud.
        @return Resultado de tipo list[RegistroEjecucion].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(RegistroEjecucion).where(
            RegistroEjecucion.id_solicitud == id_solicitud
        )
        return list(db.scalars(stmt).all())


class EjecucionRepository(RegistroEjecucionRepository):
    """
    @brief Proporciona operaciones de persistencia para Ejecucion.
    @author Christopher Gedler
    @version 1.0
    """
    pass
