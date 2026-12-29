"""
@brief Define los modelos SQLAlchemy asociados a documento.
@author Christopher Gedler
@version 1.0
"""
import uuid
from datetime import datetime, date
from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import String, Date, Numeric, DateTime, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

if TYPE_CHECKING:
    from app.models.oportunidad import OportunidadComercial
    from app.models.proyecto import Proyecto


class Documento(Base):
    """
    @brief Representa la entidad persistente Documento.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_documento: Mapped[uuid.UUID]
        id_proyecto: Mapped[uuid.UUID | None]
        id_oportunidad: Mapped[uuid.UUID | None]
        tipo: Mapped[str]
        nombre_archivo: Mapped[str]
        ruta_archivo: Mapped[str]
        hash_archivo: Mapped[str | None]
        estado_procesamiento: Mapped[str]
        fecha_carga: Mapped[datetime]
        proyecto: Mapped['Proyecto | None']
        oportunidad: Mapped['OportunidadComercial | None']
        dato_documento: Mapped['DatoDocumento | None']
    """
    __tablename__ = "documentos"

    id_documento: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    id_proyecto: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("proyectos.id_proyecto"), nullable=True
    )
    id_oportunidad: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("oportunidades_comerciales.id_oportunidad"),
        nullable=True,
    )
    tipo: Mapped[str] = mapped_column(String(50), nullable=False)
    nombre_archivo: Mapped[str] = mapped_column(String(255), nullable=False)
    ruta_archivo: Mapped[str] = mapped_column(String(500), nullable=False)
    hash_archivo: Mapped[str | None] = mapped_column(
        String(128), nullable=True, unique=True, index=True
    )
    estado_procesamiento: Mapped[str] = mapped_column(String(50), nullable=False)
    fecha_carga: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # Relaciones
    proyecto: Mapped["Proyecto | None"] = relationship(back_populates="documentos")
    oportunidad: Mapped["OportunidadComercial | None"] = relationship(
        back_populates="documentos"
    )
    dato_documento: Mapped["DatoDocumento | None"] = relationship(
        back_populates="documento",
        uselist=False,
        cascade="all, delete-orphan",
    )


class DatoDocumento(Base):
    """
    @brief Representa la entidad persistente DatoDocumento.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_dato: Mapped[uuid.UUID]
        id_documento: Mapped[uuid.UUID]
        numero_documento: Mapped[str | None]
        emisor: Mapped[str | None]
        fecha_emision: Mapped[date | None]
        base_imponible: Mapped[Decimal | None]
        impuestos: Mapped[Decimal | None]
        total: Mapped[Decimal | None]
        datos_extraidos: Mapped[dict | None]
        documento: Mapped['Documento']
    """
    __tablename__ = "datos_documento"

    id_dato: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    id_documento: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("documentos.id_documento"),
        unique=True,
        nullable=False,
    )
    numero_documento: Mapped[str | None] = mapped_column(String(100), nullable=True)
    emisor: Mapped[str | None] = mapped_column(String(150), nullable=True)
    fecha_emision: Mapped[date | None] = mapped_column(Date, nullable=True)
    base_imponible: Mapped[Decimal | None] = mapped_column(
        Numeric(12, 2), nullable=True
    )
    impuestos: Mapped[Decimal | None] = mapped_column(Numeric(12, 2), nullable=True)
    total: Mapped[Decimal | None] = mapped_column(Numeric(12, 2), nullable=True)
    datos_extraidos: Mapped[dict | None] = mapped_column(JSONB, nullable=True)

    # Relaciones
    documento: Mapped["Documento"] = relationship(back_populates="dato_documento")
