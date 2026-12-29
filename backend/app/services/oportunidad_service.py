"""
@brief Contiene la lógica de servicio definida en oportunidad_service.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID

from sqlalchemy.orm import Session

from app.core.exceptions import (
    ConflictError,
    NotFoundError,
    ValidationError,
)
from app.repositories.oportunidad_repo import (
    NotificacionRepository,
    OportunidadRepository,
)
from app.models.contacto import Contacto
from app.models.oportunidad import (
    Notificacion,
    OportunidadComercial,
)
from app.models.procesamiento import SolicitudProcesamiento
from app.schemas.oportunidad import (
    EvaluacionOportunidad,
    EvaluacionOportunidadResponse,
    NotificacionCreate,
    NotificacionAutomaticaRequest,
    OportunidadCreate,
    OportunidadUpdate,
)
from app.services.oportunidad_scoring import (
    evaluar_oportunidad as evaluar_lead_scoring,
)


class OportunidadService:
    """
    @brief Agrupa la lógica de negocio asociada a Oportunidad.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de OportunidadService.
        """
        self.oportunidad_repo = OportunidadRepository()
        self.notificacion_repo = NotificacionRepository()

    @staticmethod
    def evaluar_datos(
        data: EvaluacionOportunidad,
    ) -> EvaluacionOportunidadResponse:
        """
        @brief Evalúa datos.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo EvaluacionOportunidadResponse.
        @author Christopher Gedler
        @version 1.0
        """
        return evaluar_lead_scoring(data)

    def evaluar_oportunidad(
        self,
        data: EvaluacionOportunidad,
    ) -> EvaluacionOportunidadResponse:
        """
        @brief Evalúa oportunidad.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo EvaluacionOportunidadResponse.
        @author Christopher Gedler
        @version 1.0
        """
        return evaluar_lead_scoring(data)

    def clasificar_oportunidad(
        self,
        db: Session,
        id_oportunidad: UUID,
    ) -> OportunidadComercial:
        """
        @brief Clasifica oportunidad.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_oportunidad Identificador único de oportunidad.
        @return Resultado de tipo OportunidadComercial.
        @author Christopher Gedler
        @version 1.0
        """
        oportunidad = self.obtener_oportunidad(db, id_oportunidad)
        evaluacion = evaluar_lead_scoring(
            EvaluacionOportunidad(
                descripcion=oportunidad.descripcion,
                tipo_reforma=oportunidad.tipo_reforma,
                presupuesto_estimado=oportunidad.presupuesto_estimado,
            )
        )
        oportunidad.puntuacion = evaluacion.puntuacion
        oportunidad.prioridad = evaluacion.prioridad
        oportunidad.estado = evaluacion.estado
        db.add(oportunidad)
        db.flush()
        db.refresh(oportunidad)
        return oportunidad

    def crear_oportunidad(
        self,
        db: Session,
        data: OportunidadCreate,
    ) -> OportunidadComercial:
        """
        @brief Crea oportunidad.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo OportunidadComercial.
        @throws NotFoundError
        @throws ConflictError
        @author Christopher Gedler
        @version 1.0
        """
        if not db.get(Contacto, data.id_contacto):
            raise NotFoundError("Contacto no encontrado")
        if data.id_solicitud and not db.get(SolicitudProcesamiento, data.id_solicitud):
            raise NotFoundError(
                "Solicitud de procesamiento no encontrada"
            )
        if data.id_solicitud and self.oportunidad_repo.get_by_solicitud(
            db, data.id_solicitud
        ):
            raise ConflictError(
                "La solicitud ya esta vinculada a una oportunidad."
            )
        return self.oportunidad_repo.create(db, obj_in=data)

    def obtener_oportunidad(
        self,
        db: Session,
        id_oportunidad: UUID,
    ) -> OportunidadComercial:
        """
        @brief Obtiene oportunidad.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_oportunidad Identificador único de oportunidad.
        @return Resultado de tipo OportunidadComercial.
        @throws NotFoundError
        @author Christopher Gedler
        @version 1.0
        """
        oportunidad = self.oportunidad_repo.get(db, id_oportunidad)
        if not oportunidad:
            raise NotFoundError("Oportunidad no encontrada")
        return oportunidad

    def listar_oportunidades(
        self,
        db: Session,
        skip: int = 0,
        limit: int = 100,
    ) -> list[OportunidadComercial]:
        """
        @brief Lista oportunidades.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param skip Cantidad de registros que se omiten al consultar.
        @param limit Cantidad máxima de registros a devolver.
        @return Resultado de tipo list[OportunidadComercial].
        @author Christopher Gedler
        @version 1.0
        """
        return self.oportunidad_repo.get_multi(db, skip=skip, limit=limit)

    def actualizar_oportunidad(
        self,
        db: Session,
        id_oportunidad: UUID,
        data: OportunidadUpdate,
    ) -> OportunidadComercial:
        """
        @brief Actualiza oportunidad.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_oportunidad Identificador único de oportunidad.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo OportunidadComercial.
        @throws NotFoundError
        @throws ConflictError
        @author Christopher Gedler
        @version 1.0
        """
        oportunidad = self.obtener_oportunidad(db, id_oportunidad)
        if data.id_solicitud and not db.get(SolicitudProcesamiento, data.id_solicitud):
            raise NotFoundError(
                "Solicitud de procesamiento no encontrada"
            )
        if data.id_solicitud:
            vinculada = self.oportunidad_repo.get_by_solicitud(db, data.id_solicitud)
            if vinculada and vinculada.id_oportunidad != id_oportunidad:
                raise ConflictError(
                    "La solicitud ya esta vinculada a otra oportunidad."
                )
        return self.oportunidad_repo.update(db, db_obj=oportunidad, obj_in=data)

    def registrar_notificacion(
        self,
        db: Session,
        data: NotificacionCreate,
    ) -> Notificacion:
        """
        @brief Registra notificacion.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo Notificacion.
        @author Christopher Gedler
        @version 1.0
        """
        self.obtener_oportunidad(db, data.id_oportunidad)
        return self.notificacion_repo.create(db, obj_in=data)

    def crear_notificacion_automatica(
        self,
        db: Session,
        id_oportunidad: UUID,
        data: NotificacionAutomaticaRequest | None = None,
    ) -> Notificacion:
        """
        @brief Crea notificacion automatica.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_oportunidad Identificador único de oportunidad.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo Notificacion.
        @throws ValidationError
        @author Christopher Gedler
        @version 1.0
        """
        data = data or NotificacionAutomaticaRequest()
        oportunidad = self.obtener_oportunidad(db, id_oportunidad)
        oportunidad = self.clasificar_oportunidad(db, id_oportunidad)

        canal = data.canal or "email"
        destinatario = data.destinatario
        if not destinatario:
            destinatario = oportunidad.contacto.email

        if not destinatario:
            raise ValidationError(
                "No existe un destinatario y el contacto "
                "no tiene email registrado."
            )

        prioridad = oportunidad.prioridad or "BAJA"
        puntuacion = oportunidad.puntuacion or 0
        estado_notificacion = (
            f"NUEVA - PRIORIDAD {prioridad} " f"- LEAD SCORING {puntuacion}"
        )

        existentes = self.notificacion_repo.get_by_oportunidad(db, id_oportunidad)
        for existente in existentes:
            if (
                existente.destinatario == destinatario
                and existente.estado == estado_notificacion
            ):
                return existente

        notificacion = NotificacionCreate(
            id_oportunidad=id_oportunidad,
            canal=canal,
            destinatario=destinatario,
            estado=estado_notificacion,
        )
        return self.notificacion_repo.create(db, obj_in=notificacion)
