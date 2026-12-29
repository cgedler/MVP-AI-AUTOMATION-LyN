"""
@brief Contiene la lógica de servicio definida en proyecto_service.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID

from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.repositories.proyecto_repo import (
    ProyectoRepository,
    TareaProyectoRepository,
)
from app.models.contacto import Cliente
from app.models.oportunidad import OportunidadComercial
from app.models.proyecto import Proyecto, TareaProyecto
from app.schemas.proyecto import (
    ProyectoCreate,
    ProyectoUpdate,
    TareaCreate,
    TareaUpdate,
)


class ProyectoService:
    """
    @brief Agrupa la lógica de negocio asociada a Proyecto.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de ProyectoService.
        """
        self.proyecto_repo = ProyectoRepository()
        self.tarea_repo = TareaProyectoRepository()

    def crear_proyecto(self, db: Session, data: ProyectoCreate) -> Proyecto:
        """
        @brief Crea proyecto.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo Proyecto.
        @throws NotFoundError
        @throws ConflictError
        @author Christopher Gedler
        @version 1.0
        """
        cliente = db.get(Cliente, data.id_cliente)
        if cliente is None:
            raise NotFoundError("Cliente no encontrado")
        oportunidad = db.get(
            OportunidadComercial, data.id_oportunidad
        )
        if oportunidad is None:
            raise NotFoundError("Oportunidad no encontrada")
        if oportunidad.id_contacto != cliente.id_contacto:
            raise ConflictError(
                "El cliente y la oportunidad pertenecen a contactos distintos"
            )
        if self.proyecto_repo.get_by_oportunidad(db, data.id_oportunidad):
            raise ConflictError("La oportunidad ya tiene un proyecto.")
        return self.proyecto_repo.create(db, obj_in=data)

    def obtener_proyecto(self, db: Session, id_proyecto: UUID) -> Proyecto:
        """
        @brief Obtiene proyecto.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_proyecto Identificador único de proyecto.
        @return Resultado de tipo Proyecto.
        @throws NotFoundError
        @author Christopher Gedler
        @version 1.0
        """
        proyecto = self.proyecto_repo.get(db, id_proyecto)
        if not proyecto:
            raise NotFoundError("Proyecto no encontrado")
        return proyecto

    def listar_proyectos(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> list[Proyecto]:
        """
        @brief Lista proyectos.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param skip Cantidad de registros que se omiten al consultar.
        @param limit Cantidad máxima de registros a devolver.
        @return Resultado de tipo list[Proyecto].
        @author Christopher Gedler
        @version 1.0
        """
        return self.proyecto_repo.get_multi(db, skip=skip, limit=limit)

    def actualizar_proyecto(
        self,
        db: Session,
        id_proyecto: UUID,
        data: ProyectoUpdate,
    ) -> Proyecto:
        """
        @brief Actualiza proyecto.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_proyecto Identificador único de proyecto.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo Proyecto.
        @author Christopher Gedler
        @version 1.0
        """
        proyecto = self.obtener_proyecto(db, id_proyecto)
        return self.proyecto_repo.update(db, db_obj=proyecto, obj_in=data)

    def eliminar_proyecto(self, db: Session, id_proyecto: UUID) -> Proyecto | None:
        """
        @brief Elimina proyecto.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_proyecto Identificador único de proyecto.
        @return Resultado de tipo Proyecto | None.
        @author Christopher Gedler
        @version 1.0
        """
        self.obtener_proyecto(db, id_proyecto)
        return self.proyecto_repo.delete(db, id=id_proyecto)

    def crear_tarea(self, db: Session, data: TareaCreate) -> TareaProyecto:
        """
        @brief Crea tarea.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo TareaProyecto.
        @author Christopher Gedler
        @version 1.0
        """
        self.obtener_proyecto(db, data.id_proyecto)
        return self.tarea_repo.create(db, obj_in=data)

    def actualizar_tarea(
        self,
        db: Session,
        id_tarea: UUID,
        data: TareaUpdate,
    ) -> TareaProyecto:
        """
        @brief Actualiza tarea.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_tarea Identificador único de tarea.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo TareaProyecto.
        @throws NotFoundError
        @author Christopher Gedler
        @version 1.0
        """
        tarea = self.tarea_repo.get(db, id_tarea)
        if not tarea:
            raise NotFoundError("Tarea no encontrada")
        return self.tarea_repo.update(db, db_obj=tarea, obj_in=data)
