"""
@brief Contiene la lógica de servicio definida en procesamiento_service.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID

from sqlalchemy.orm import Session

from app.core.exceptions import ConflictError, NotFoundError
from app.repositories.procesamiento_repo import (
    RegistroEjecucionRepository,
    SolicitudProcesamientoRepository,
)
from app.models.procesamiento import (
    RegistroEjecucion,
    SolicitudProcesamiento,
)
from app.schemas.procesamiento import (
    EjecucionCreate,
    EjecucionUpdate,
    SolicitudCreate,
    SolicitudUpdate,
)


class ProcesamientoService:
    """
    @brief Agrupa la lógica de negocio asociada a Procesamiento.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de ProcesamientoService.
        """
        self.solicitud_repo = SolicitudProcesamientoRepository()
        self.ejecucion_repo = RegistroEjecucionRepository()

    def registrar_solicitud(
        self, db: Session, data: SolicitudCreate
    ) -> SolicitudProcesamiento:
        """
        @brief Registra solicitud.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo SolicitudProcesamiento.
        @throws ConflictError
        @author Christopher Gedler
        @version 1.0
        """
        existente = self.solicitud_repo.get_by_evento_externo(
            db, data.evento_externo_id
        )
        if existente:
            raise ConflictError(
                f"El evento_externo_id "
                f"'{data.evento_externo_id}' ya fue recibido."
            )
        return self.solicitud_repo.create(db, obj_in=data)

    def registrar_ejecucion(
        self, db: Session, data: EjecucionCreate
    ) -> RegistroEjecucion:
        """
        @brief Registra ejecucion.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo RegistroEjecucion.
        @throws NotFoundError
        @author Christopher Gedler
        @version 1.0
        """
        solicitud = self.solicitud_repo.get(db, data.id_solicitud)
        if not solicitud:
            raise NotFoundError(
                "Solicitud de procesamiento no encontrada"
            )
        return self.ejecucion_repo.create(db, obj_in=data)

    def obtener_solicitud(
        self, db: Session, id_solicitud: UUID
    ) -> SolicitudProcesamiento:
        """
        @brief Obtiene solicitud.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_solicitud Identificador único de solicitud.
        @return Resultado de tipo SolicitudProcesamiento.
        @throws NotFoundError
        @author Christopher Gedler
        @version 1.0
        """
        solicitud = self.solicitud_repo.get(db, id_solicitud)
        if not solicitud:
            raise NotFoundError("Solicitud no encontrada")
        return solicitud

    def listar_solicitudes(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> list[SolicitudProcesamiento]:
        """
        @brief Lista solicitudes.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param skip Cantidad de registros que se omiten al consultar.
        @param limit Cantidad máxima de registros a devolver.
        @return Resultado de tipo list[SolicitudProcesamiento].
        @author Christopher Gedler
        @version 1.0
        """
        return self.solicitud_repo.get_multi(db, skip=skip, limit=limit)

    def listar_ejecuciones(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> list[RegistroEjecucion]:
        """
        @brief Lista las ejecuciones de procesamiento registradas.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param skip Cantidad de registros que se omiten al consultar.
        @param limit Cantidad máxima de registros a devolver.
        @return Resultado de tipo list[RegistroEjecucion].
        @author Christopher Gedler
        @version 1.0
        """
        return self.ejecucion_repo.get_multi(db, skip=skip, limit=limit)

    def actualizar_solicitud(
        self,
        db: Session,
        id_solicitud: UUID,
        data: SolicitudUpdate,
    ) -> SolicitudProcesamiento:
        """
        @brief Actualiza solicitud.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_solicitud Identificador único de solicitud.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo SolicitudProcesamiento.
        @author Christopher Gedler
        @version 1.0
        """
        solicitud = self.obtener_solicitud(db, id_solicitud)
        return self.solicitud_repo.update(db, db_obj=solicitud, obj_in=data)

    def actualizar_ejecucion(
        self,
        db: Session,
        id_ejecucion: UUID,
        data: EjecucionUpdate,
    ) -> RegistroEjecucion:
        """
        @brief Actualiza ejecucion.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_ejecucion Identificador único de ejecucion.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo RegistroEjecucion.
        @throws NotFoundError
        @author Christopher Gedler
        @version 1.0
        """
        ejecucion = self.ejecucion_repo.get(db, id_ejecucion)
        if not ejecucion:
            raise NotFoundError("Registro de ejecucion no encontrado")
        return self.ejecucion_repo.update(db, db_obj=ejecucion, obj_in=data)
