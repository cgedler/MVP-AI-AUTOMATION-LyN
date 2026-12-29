"""
@brief Define los modelos SQLAlchemy asociados a procesamiento.
@author Christopher Gedler
@version 1.0
"""
import uuid
from datetime import datetime
from typing import TYPE_CHECKING
from sqlalchemy import String, Text, Integer, DateTime, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

if TYPE_CHECKING:
    from app.models.oportunidad import OportunidadComercial


class SolicitudProcesamiento(Base):
    """
    @brief Representa la entidad persistente SolicitudProcesamiento.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_solicitud: Mapped[uuid.UUID]
        evento_externo_id: Mapped[str]
        tipo_evento: Mapped[str]
        origen: Mapped[str]
        estado: Mapped[str]
        fecha_recepcion: Mapped[datetime]
        oportunidad: Mapped['OportunidadComercial | None']
        ejecuciones: Mapped[list['RegistroEjecucion']]
    """
    __tablename__ = "solicitudes_procesamiento"

    id_solicitud: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    evento_externo_id: Mapped[str] = mapped_column(
        String(150), unique=True, nullable=False
    )
    tipo_evento: Mapped[str] = mapped_column(String(100), nullable=False)
    origen: Mapped[str] = mapped_column(String(100), nullable=False)
    estado: Mapped[str] = mapped_column(String(50), nullable=False)
    fecha_recepcion: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # Relaciones
    oportunidad: Mapped["OportunidadComercial | None"] = relationship(
        back_populates="solicitud", uselist=False
    )
    ejecuciones: Mapped[list["RegistroEjecucion"]] = relationship(
        back_populates="solicitud",
        cascade="all, delete-orphan",
    )


class RegistroEjecucion(Base):
    """
    @brief Representa la entidad persistente RegistroEjecucion.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_ejecucion: Mapped[uuid.UUID]
        id_solicitud: Mapped[uuid.UUID]
        numero_intento: Mapped[int]
        estado: Mapped[str]
        mensaje_error: Mapped[str | None]
        fecha_inicio: Mapped[datetime]
        fecha_fin: Mapped[datetime | None]
        solicitud: Mapped['SolicitudProcesamiento']
    """
    __tablename__ = "registros_ejecucion"

    id_ejecucion: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    id_solicitud: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("solicitudes_procesamiento.id_solicitud"),
        nullable=False,
    )
    numero_intento: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    estado: Mapped[str] = mapped_column(String(50), nullable=False)
    mensaje_error: Mapped[str | None] = mapped_column(Text, nullable=True)
    fecha_inicio: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    fecha_fin: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    # Relaciones
    solicitud: Mapped["SolicitudProcesamiento"] = relationship(
        back_populates="ejecuciones"
    )
