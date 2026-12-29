"""
@brief Define repositorios de acceso a datos para contacto.
@author Christopher Gedler
@version 1.0
"""
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.repositories.base import BaseRepository
from app.models.contacto import Contacto
from app.schemas.contacto import ContactoCreate, ContactoUpdate


class ContactoRepository(BaseRepository[Contacto, ContactoCreate, ContactoUpdate]):
    """
    @brief Proporciona operaciones de persistencia para Contacto.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de ContactoRepository.
        """
        super().__init__(Contacto)

    # Método personalizado exclusivo de Contacto
    def get_by_email(self, db: Session, email: str) -> Contacto | None:
        """
        @brief Obtiene by email.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param email Dirección de correo utilizada como criterio de búsqueda.
        @return Resultado de tipo Contacto | None.
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(Contacto).where(Contacto.email == email)
        return db.scalar(stmt)
