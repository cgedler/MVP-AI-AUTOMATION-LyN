"""
@brief Contiene la lógica de servicio definida en contacto_service.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID
from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.repositories.contacto_repo import ContactoRepository
from app.repositories.base import BaseRepository
from app.models.contacto import Prospecto, Cliente, Interaccion
from app.schemas.contacto import (
    ContactoCreate,
    ContactoUpdate,
    ProspectoCreate,
    ProspectoUpdate,
    ClienteCreate,
    ClienteUpdate,
    InteraccionCreate,
    InteraccionUpdate,
)


class ContactoService:
    """
    @brief Agrupa la lógica de negocio asociada a Contacto.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de ContactoService.
        """
        self.contacto_repo = ContactoRepository()
        self.prospecto_repo = BaseRepository[
            Prospecto, ProspectoCreate, ProspectoUpdate
        ](Prospecto)
        self.cliente_repo = BaseRepository[Cliente, ClienteCreate, ClienteUpdate](
            Cliente
        )
        self.interaccion_repo = BaseRepository[
            Interaccion, InteraccionCreate, InteraccionUpdate
        ](Interaccion)

    # --- CONTACTO ---
    def crear_contacto(self, db: Session, data: ContactoCreate):
        """
        @brief Crea contacto.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @return Resultado devuelto por la operación.
        @throws ConflictError
        @author Christopher Gedler
        @version 1.0
        """
        if data.email and self.contacto_repo.get_by_email(db, data.email):
            raise ConflictError(
                "Ya existe un contacto registrado con ese email."
            )
        return self.contacto_repo.create(db, obj_in=data)

    def obtener_contacto(self, db: Session, id_contacto: UUID):
        """
        @brief Obtiene contacto.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_contacto Identificador único de contacto.
        @return Resultado devuelto por la operación.
        @throws NotFoundError
        @author Christopher Gedler
        @version 1.0
        """
        contacto = self.contacto_repo.get(db, id_contacto)
        if not contacto:
            raise NotFoundError("Contacto no encontrado")
        return contacto

    def listar_contactos(self, db: Session, skip: int = 0, limit: int = 100):
        """
        @brief Lista contactos.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param skip Cantidad de registros que se omiten al consultar.
        @param limit Cantidad máxima de registros a devolver.
        @return Resultado devuelto por la operación.
        @author Christopher Gedler
        @version 1.0
        """
        return self.contacto_repo.get_multi(db, skip=skip, limit=limit)

    def actualizar_contacto(self, db: Session, id_contacto: UUID, data: ContactoUpdate):
        """
        @brief Actualiza contacto.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_contacto Identificador único de contacto.
        @param data Datos de entrada de la operación.
        @return Resultado devuelto por la operación.
        @throws ConflictError
        @author Christopher Gedler
        @version 1.0
        """
        contacto = self.obtener_contacto(db, id_contacto)
        if data.email:
            existente = self.contacto_repo.get_by_email(db, data.email)
            if existente and existente.id_contacto != id_contacto:
                raise ConflictError(
                    "Ya existe un contacto registrado con ese email."
                )
        return self.contacto_repo.update(db, db_obj=contacto, obj_in=data)

    # --- PROSPECTO Y CLIENTE ---
    def registrar_prospecto(self, db: Session, data: ProspectoCreate):
        """
        @brief Registra prospecto.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @return Resultado devuelto por la operación.
        @throws ConflictError
        @author Christopher Gedler
        @version 1.0
        """
        contacto = self.obtener_contacto(db, data.id_contacto)
        if contacto.prospecto:
            raise ConflictError("Este contacto ya es un prospecto")
        return self.prospecto_repo.create(db, obj_in=data)

    def convertir_a_cliente(self, db: Session, data: ClienteCreate):
        """
        @brief Convierte a cliente.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @return Resultado devuelto por la operación.
        @throws ConflictError
        @author Christopher Gedler
        @version 1.0
        """
        contacto = self.obtener_contacto(db, data.id_contacto)
        if contacto.cliente:
            raise ConflictError("Este contacto ya es un cliente")
        return self.cliente_repo.create(db, obj_in=data)

    # --- INTERACCIONES ---
    def registrar_interaccion(self, db: Session, data: InteraccionCreate):
        """
        @brief Registra interaccion.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @return Resultado devuelto por la operación.
        @author Christopher Gedler
        @version 1.0
        """
        self.obtener_contacto(db, data.id_contacto)
        return self.interaccion_repo.create(db, obj_in=data)
