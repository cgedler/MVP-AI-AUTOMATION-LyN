"""
@brief Contiene la lógica de servicio definida en documento_service.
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
from app.repositories.base import BaseRepository
from app.repositories.documento_repo import DocumentoRepository
from app.models.documento import DatoDocumento, Documento
from app.models.oportunidad import OportunidadComercial
from app.models.proyecto import Proyecto
from app.schemas.documento import (
    DatoDocumentoCreate,
    DatoDocumentoUpdate,
    DocumentoCreate,
    DocumentoUpdate,
)


class DocumentoService:
    """
    @brief Agrupa la lógica de negocio asociada a Documento.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self):
        """
        @brief Inicializa una instancia de DocumentoService.
        """
        self.documento_repo = DocumentoRepository()
        self.dato_documento_repo = BaseRepository[
            DatoDocumento,
            DatoDocumentoCreate,
            DatoDocumentoUpdate,
        ](DatoDocumento)

    def crear_documento(self, db: Session, data: DocumentoCreate) -> Documento:
        """
        @brief Crea documento.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo Documento.
        @throws NotFoundError
        @throws ConflictError
        @author Christopher Gedler
        @version 1.0
        """
        proyecto = None
        oportunidad = None

        if data.id_proyecto:
            proyecto = db.get(Proyecto, data.id_proyecto)
        if data.id_proyecto and proyecto is None:
            raise NotFoundError("Proyecto no encontrado")
        if data.id_oportunidad:
            oportunidad = db.get(
                OportunidadComercial, data.id_oportunidad
            )
        if data.id_oportunidad and oportunidad is None:
            raise NotFoundError("Oportunidad no encontrada")
        if proyecto and oportunidad:
            if proyecto.id_oportunidad != oportunidad.id_oportunidad:
                raise ConflictError(
                    "El proyecto y la oportunidad no estan relacionados"
                )
        if data.hash_archivo:
            existente = self.documento_repo.get_by_hash(db, data.hash_archivo)
            if existente:
                raise ConflictError("Ya existe un documento con ese hash.")
        return self.documento_repo.create(db, obj_in=data)

    def obtener_documento(self, db: Session, id_documento: UUID) -> Documento:
        """
        @brief Obtiene documento.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_documento Identificador único de documento.
        @return Resultado de tipo Documento.
        @throws NotFoundError
        @author Christopher Gedler
        @version 1.0
        """
        documento = self.documento_repo.get(db, id_documento)
        if not documento:
            raise NotFoundError("Documento no encontrado")
        return documento

    def listar_documentos(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> list[Documento]:
        """
        @brief Lista documentos.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param skip Cantidad de registros que se omiten al consultar.
        @param limit Cantidad máxima de registros a devolver.
        @return Resultado de tipo list[Documento].
        @author Christopher Gedler
        @version 1.0
        """
        return self.documento_repo.get_multi(db, skip=skip, limit=limit)

    def actualizar_documento(
        self,
        db: Session,
        id_documento: UUID,
        data: DocumentoUpdate,
    ) -> Documento:
        """
        @brief Actualiza documento.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_documento Identificador único de documento.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo Documento.
        @throws ValidationError
        @throws NotFoundError
        @throws ConflictError
        @author Christopher Gedler
        @version 1.0
        """
        documento = self.obtener_documento(db, id_documento)
        id_proyecto = (
            data.id_proyecto
            if data.id_proyecto is not None
            else documento.id_proyecto
        )
        id_oportunidad = (
            data.id_oportunidad
            if data.id_oportunidad is not None
            else documento.id_oportunidad
        )

        if not id_proyecto and not id_oportunidad:
            raise ValidationError(
                "El documento debe asociarse a un proyecto o una oportunidad"
            )

        proyecto = db.get(Proyecto, id_proyecto) if id_proyecto else None
        oportunidad = (
            db.get(OportunidadComercial, id_oportunidad)
            if id_oportunidad
            else None
        )
        if id_proyecto and proyecto is None:
            raise NotFoundError("Proyecto no encontrado")
        if id_oportunidad and oportunidad is None:
            raise NotFoundError("Oportunidad no encontrada")
        if proyecto and oportunidad:
            if proyecto.id_oportunidad != oportunidad.id_oportunidad:
                raise ConflictError(
                    "El proyecto y la oportunidad no estan relacionados"
                )
        return self.documento_repo.update(db, db_obj=documento, obj_in=data)

    def eliminar_documento(self, db: Session, id_documento: UUID) -> Documento | None:
        """
        @brief Elimina documento.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id_documento Identificador único de documento.
        @return Resultado de tipo Documento | None.
        @author Christopher Gedler
        @version 1.0
        """
        self.obtener_documento(db, id_documento)
        return self.documento_repo.delete(db, id=id_documento)

    def registrar_datos_documento(
        self, db: Session, data: DatoDocumentoCreate
    ) -> DatoDocumento:
        """
        @brief Registra datos documento.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param data Datos de entrada de la operación.
        @return Resultado de tipo DatoDocumento.
        @throws ConflictError
        @author Christopher Gedler
        @version 1.0
        """
        self.obtener_documento(db, data.id_documento)
        if self.documento_repo.get_dato_documento(db, data.id_documento):
            raise ConflictError(
                "El documento ya tiene datos extraidos."
            )
        return self.dato_documento_repo.create(db, obj_in=data)
