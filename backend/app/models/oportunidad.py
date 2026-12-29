"""
@brief Define los modelos SQLAlchemy asociados a oportunidad.
@author Christopher Gedler
@version 1.0
"""
import uuid
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import (
    String,
    Text,
    Integer,
    Numeric,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

if TYPE_CHECKING:
    from app.models.contacto import Contacto
    from app.models.documento import Documento
    from app.models.procesamiento import SolicitudProcesamiento
    from app.models.proyecto import Proyecto


class OportunidadComercial(Base):
    """
    @brief Representa la entidad persistente OportunidadComercial.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_oportunidad: Mapped[uuid.UUID]
        id_contacto: Mapped[uuid.UUID]
        id_solicitud: Mapped[uuid.UUID | None]
        descripcion: Mapped[str | None]
        tipo_reforma: Mapped[str | None]
        presupuesto_estimado: Mapped[Decimal | None]
        puntuacion: Mapped[int | None]
        prioridad: Mapped[str | None]
        estado: Mapped[str]
        fecha_creacion: Mapped[datetime]
        contacto: Mapped['Contacto']
        solicitud: Mapped['SolicitudProcesamiento | None']
        proyecto: Mapped['Proyecto | None']
        documentos: Mapped[list['Documento']]
        notificaciones: Mapped[list['Notificacion']]
    """
    __tablename__ = "oportunidades_comerciales"

    id_oportunidad: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    id_contacto: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("contactos.id_contacto"), nullable=False
    )
    id_solicitud: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("solicitudes_procesamiento.id_solicitud"),
        unique=True,
        nullable=True,
    )
    descripcion: Mapped[str | None] = mapped_column(Text, nullable=True)
    tipo_reforma: Mapped[str | None] = mapped_column(String(100), nullable=True)
    presupuesto_estimado: Mapped[Decimal | None] = mapped_column(
        Numeric(12, 2), nullable=True
    )
    puntuacion: Mapped[int | None] = mapped_column(Integer, nullable=True)
    prioridad: Mapped[str | None] = mapped_column(String(50), nullable=True)
    estado: Mapped[str] = mapped_column(String(50), nullable=False)
    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # Relaciones
    contacto: Mapped["Contacto"] = relationship(back_populates="oportunidades")
    solicitud: Mapped["SolicitudProcesamiento | None"] = relationship(
        back_populates="oportunidad"
    )
    proyecto: Mapped["Proyecto | None"] = relationship(
        back_populates="oportunidad", uselist=False
    )
    documentos: Mapped[list["Documento"]] = relationship(
        back_populates="oportunidad"
    )
    notificaciones: Mapped[list["Notificacion"]] = relationship(
        back_populates="oportunidad",
        cascade="all, delete-orphan",
    )


class Notificacion(Base):
    """
    @brief Representa la entidad persistente Notificacion.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_notificacion: Mapped[uuid.UUID]
        id_oportunidad: Mapped[uuid.UUID]
        canal: Mapped[str]
        destinatario: Mapped[str]
        estado: Mapped[str]
        fecha_creacion: Mapped[datetime]
        oportunidad: Mapped['OportunidadComercial']
    """
    __tablename__ = "notificaciones"
    __table_args__ = (
        UniqueConstraint(
            "id_oportunidad",
            "canal",
            "destinatario",
            "estado",
            name="uq_notificacion_contenido",
        ),
    )

    id_notificacion: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    id_oportunidad: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey(
            "oportunidades_comerciales.id_oportunidad",
            ondelete="CASCADE",
        ),
        nullable=False,
    )
    canal: Mapped[str] = mapped_column(String(50), nullable=False)
    destinatario: Mapped[str] = mapped_column(String(150), nullable=False)
    estado: Mapped[str] = mapped_column(String(50), nullable=False)
    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # Relaciones
    oportunidad: Mapped["OportunidadComercial"] = relationship(
        back_populates="notificaciones"
    )
