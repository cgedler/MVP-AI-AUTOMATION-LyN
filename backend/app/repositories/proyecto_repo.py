"""
@brief Define repositorios de acceso a datos para proyecto.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.proyecto import Proyecto, TareaProyecto
from app.repositories.base import BaseRepository
from app.schemas.proyecto import (
    ProyectoCreate,
    ProyectoUpdate,
    TareaCreate,
    TareaUpdate,
)


class ProyectoRepository(BaseRepository[Proyecto, ProyectoCreate, ProyectoUpdate]):
    """
    @brief Proporciona operaciones de persistencia para Proyecto.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de ProyectoRepository.
        """
        super().__init__(Proyecto)

    def get_by_cliente(self, db: Session, id_cliente: UUID) -> list[Proyecto]:
        """
        @brief Obtiene by cliente.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_cliente Identificador único de cliente.
        @return Resultado de tipo list[Proyecto].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(Proyecto).where(Proyecto.id_cliente == id_cliente)
        return list(db.scalars(stmt).all())

    def get_by_oportunidad(self, db: Session, id_oportunidad: UUID) -> Proyecto | None:
        """
        @brief Obtiene by oportunidad.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_oportunidad Identificador único de oportunidad.
        @return Resultado de tipo Proyecto | None.
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(Proyecto).where(Proyecto.id_oportunidad == id_oportunidad)
        return db.scalar(stmt)

    def get_by_estado(self, db: Session, estado: str) -> list[Proyecto]:
        """
        @brief Obtiene by estado.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param estado Estado utilizado como criterio de búsqueda o modificación.
        @return Resultado de tipo list[Proyecto].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(Proyecto).where(Proyecto.estado == estado)
        return list(db.scalars(stmt).all())


class TareaProyectoRepository(BaseRepository[TareaProyecto, TareaCreate, TareaUpdate]):
    """
    @brief Proporciona operaciones de persistencia para TareaProyecto.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de TareaProyectoRepository.
        """
        super().__init__(TareaProyecto)

    def get_by_proyecto(self, db: Session, id_proyecto: UUID) -> list[TareaProyecto]:
        """
        @brief Obtiene by proyecto.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_proyecto Identificador único de proyecto.
        @return Resultado de tipo list[TareaProyecto].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(TareaProyecto).where(TareaProyecto.id_proyecto == id_proyecto)
        return list(db.scalars(stmt).all())
