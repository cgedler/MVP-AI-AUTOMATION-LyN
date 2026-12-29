"""
@brief Define repositorios de acceso a datos para oportunidad.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.oportunidad import Notificacion, OportunidadComercial
from app.repositories.base import BaseRepository
from app.schemas.oportunidad import (
    NotificacionCreate,
    NotificacionUpdate,
    OportunidadCreate,
    OportunidadUpdate,
)


class OportunidadRepository(
    BaseRepository[
        OportunidadComercial,
        OportunidadCreate,
        OportunidadUpdate,
    ]
):
    """
    @brief Proporciona operaciones de persistencia para Oportunidad.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de OportunidadRepository.
        """
        super().__init__(OportunidadComercial)

    def get_by_contacto(
        self, db: Session, id_contacto: UUID
    ) -> list[OportunidadComercial]:
        """
        @brief Obtiene by contacto.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_contacto Identificador único de contacto.
        @return Resultado de tipo list[OportunidadComercial].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(OportunidadComercial).where(
            OportunidadComercial.id_contacto == id_contacto
        )
        return list(db.scalars(stmt).all())

    def get_by_estado(self, db: Session, estado: str) -> list[OportunidadComercial]:
        """
        @brief Obtiene by estado.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param estado Estado utilizado como criterio de búsqueda o modificación.
        @return Resultado de tipo list[OportunidadComercial].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(OportunidadComercial).where(OportunidadComercial.estado == estado)
        return list(db.scalars(stmt).all())

    def get_by_solicitud(
        self, db: Session, id_solicitud: UUID
    ) -> OportunidadComercial | None:
        """
        @brief Obtiene by solicitud.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_solicitud Identificador único de solicitud.
        @return Resultado de tipo OportunidadComercial | None.
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(OportunidadComercial).where(
            OportunidadComercial.id_solicitud == id_solicitud
        )
        return db.scalar(stmt)


class NotificacionRepository(
    BaseRepository[
        Notificacion,
        NotificacionCreate,
        NotificacionUpdate,
    ]
):
    """
    @brief Proporciona operaciones de persistencia para Notificacion.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de NotificacionRepository.
        """
        super().__init__(Notificacion)

    def get_by_oportunidad(
        self, db: Session, id_oportunidad: UUID
    ) -> list[Notificacion]:
        """
        @brief Obtiene by oportunidad.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_oportunidad Identificador único de oportunidad.
        @return Resultado de tipo list[Notificacion].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(Notificacion).where(Notificacion.id_oportunidad == id_oportunidad)
        return list(db.scalars(stmt).all())
