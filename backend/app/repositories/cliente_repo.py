"""
@brief Define repositorios de acceso a datos para cliente.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.contacto import Cliente
from app.repositories.base import BaseRepository
from app.schemas.contacto import ClienteCreate, ClienteUpdate


class ClienteRepository(BaseRepository[Cliente, ClienteCreate, ClienteUpdate]):
    """
    @brief Proporciona operaciones de persistencia para Cliente.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de ClienteRepository.
        """
        super().__init__(Cliente)

    def create(
        self,
        db: Session,
        data: ClienteCreate | None = None,
        *,
        obj_in: ClienteCreate | None = None,
    ) -> Cliente:
        """
        @brief Implementa la operación create.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @param obj_in Objeto de entrada que contiene los datos a persistir.
        @return Resultado de tipo Cliente.
        @throws TypeError
        @author Christopher Gedler
        @version 1.0
        """
        payload = obj_in if obj_in is not None else data
        if payload is None:
            raise TypeError("Se requiere data u obj_in para crear el cliente.")
        return super().create(db, obj_in=payload)

    def get_all(self, db: Session) -> list[Cliente]:
        """
        @brief Obtiene all.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @return Resultado de tipo list[Cliente].
        @author Christopher Gedler
        @version 1.0
        """
        return self.get_multi(db)

    def get_by_contacto(self, db: Session, id_contacto: UUID) -> Cliente | None:
        """
        @brief Obtiene by contacto.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_contacto Identificador único de contacto.
        @return Resultado de tipo Cliente | None.
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(Cliente).where(Cliente.id_contacto == id_contacto)
        return db.scalar(stmt)

    def get_by_estado(self, db: Session, estado: str) -> list[Cliente]:
        """
        @brief Obtiene by estado.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param estado Estado utilizado como criterio de búsqueda o modificación.
        @return Resultado de tipo list[Cliente].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(Cliente).where(Cliente.estado == estado)
        return list(db.scalars(stmt).all())
