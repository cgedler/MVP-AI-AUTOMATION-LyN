"""
@brief Define los modelos SQLAlchemy asociados a contacto.
@author Christopher Gedler
@version 1.0
"""
import uuid
from datetime import datetime
from typing import TYPE_CHECKING
from sqlalchemy import String, Text, DateTime, ForeignKey, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

if TYPE_CHECKING:
    from app.models.oportunidad import OportunidadComercial
    from app.models.proyecto import Proyecto


class Contacto(Base):
    """
    @brief Representa la entidad persistente Contacto.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_contacto: Mapped[uuid.UUID]
        nombre: Mapped[str]
        telefono: Mapped[str | None]
        email: Mapped[str | None]
        fecha_registro: Mapped[datetime]
        prospecto: Mapped['Prospecto | None']
        cliente: Mapped['Cliente | None']
        interacciones: Mapped[list['Interaccion']]
        oportunidades: Mapped[list['OportunidadComercial']]
    """
    __tablename__ = "contactos"

    id_contacto: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    nombre: Mapped[str] = mapped_column(String(150), nullable=False)
    telefono: Mapped[str | None] = mapped_column(String(50), nullable=True)
    email: Mapped[str | None] = mapped_column(
        String(150), nullable=True, unique=True, index=True
    )
    fecha_registro: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # Relaciones
    prospecto: Mapped["Prospecto | None"] = relationship(
        back_populates="contacto", uselist=False, cascade="all, delete-orphan"
    )
    cliente: Mapped["Cliente | None"] = relationship(
        back_populates="contacto", uselist=False, cascade="all, delete-orphan"
    )
    interacciones: Mapped[list["Interaccion"]] = relationship(
        back_populates="contacto", cascade="all, delete-orphan"
    )
    oportunidades: Mapped[list["OportunidadComercial"]] = relationship(
        back_populates="contacto"
    )


class Prospecto(Base):
    """
    @brief Representa la entidad persistente Prospecto.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_prospecto: Mapped[uuid.UUID]
        id_contacto: Mapped[uuid.UUID]
        fecha_alta: Mapped[datetime]
        estado: Mapped[str]
        contacto: Mapped['Contacto']
    """
    __tablename__ = "prospectos"

    id_prospecto: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    id_contacto: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("contactos.id_contacto"),
        unique=True,
        nullable=False,
    )
    fecha_alta: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    estado: Mapped[str] = mapped_column(String(50), nullable=False)

    # Relaciones
    contacto: Mapped["Contacto"] = relationship(back_populates="prospecto")


class Cliente(Base):
    """
    @brief Representa la entidad persistente Cliente.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_cliente: Mapped[uuid.UUID]
        id_contacto: Mapped[uuid.UUID]
        fecha_alta: Mapped[datetime]
        estado: Mapped[str]
        contacto: Mapped['Contacto']
        proyectos: Mapped[list['Proyecto']]
    """
    __tablename__ = "clientes"

    id_cliente: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    id_contacto: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("contactos.id_contacto"),
        unique=True,
        nullable=False,
    )
    fecha_alta: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    estado: Mapped[str] = mapped_column(String(50), nullable=False)

    # Relaciones
    contacto: Mapped["Contacto"] = relationship(back_populates="cliente")
    proyectos: Mapped[list["Proyecto"]] = relationship(back_populates="cliente")


class Interaccion(Base):
    """
    @brief Representa la entidad persistente Interaccion.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_interaccion: Mapped[uuid.UUID]
        id_contacto: Mapped[uuid.UUID]
        canal: Mapped[str]
        mensaje: Mapped[str]
        fecha: Mapped[datetime]
        contacto: Mapped['Contacto']
    """
    __tablename__ = "interacciones"

    id_interaccion: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    id_contacto: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("contactos.id_contacto"), nullable=False
    )
    canal: Mapped[str] = mapped_column(String(50), nullable=False)
    mensaje: Mapped[str] = mapped_column(Text, nullable=False)
    fecha: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    # Relaciones
    contacto: Mapped["Contacto"] = relationship(back_populates="interacciones")
