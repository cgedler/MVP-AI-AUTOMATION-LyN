"""
@brief Define los modelos SQLAlchemy asociados a proyecto.
@author Christopher Gedler
@version 1.0
"""
import uuid
from datetime import date
from typing import TYPE_CHECKING
from sqlalchemy import String, Text, Date, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

if TYPE_CHECKING:
    from app.models.contacto import Cliente
    from app.models.documento import Documento
    from app.models.oportunidad import OportunidadComercial


class Proyecto(Base):
    """
    @brief Representa la entidad persistente Proyecto.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_proyecto: Mapped[uuid.UUID]
        id_cliente: Mapped[uuid.UUID]
        id_oportunidad: Mapped[uuid.UUID]
        nombre: Mapped[str]
        descripcion: Mapped[str | None]
        estado: Mapped[str]
        fecha_inicio: Mapped[date | None]
        fecha_fin: Mapped[date | None]
        cliente: Mapped['Cliente']
        oportunidad: Mapped['OportunidadComercial']
        tareas: Mapped[list['TareaProyecto']]
        documentos: Mapped[list['Documento']]
    """
    __tablename__ = "proyectos"

    id_proyecto: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    id_cliente: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("clientes.id_cliente"), nullable=False
    )
    id_oportunidad: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("oportunidades_comerciales.id_oportunidad"),
        unique=True,
        nullable=False,
    )
    nombre: Mapped[str] = mapped_column(String(150), nullable=False)
    descripcion: Mapped[str | None] = mapped_column(Text, nullable=True)
    estado: Mapped[str] = mapped_column(String(50), nullable=False)
    fecha_inicio: Mapped[date | None] = mapped_column(Date, nullable=True)
    fecha_fin: Mapped[date | None] = mapped_column(Date, nullable=True)

    # Relaciones
    cliente: Mapped["Cliente"] = relationship(back_populates="proyectos")
    oportunidad: Mapped["OportunidadComercial"] = relationship(
        back_populates="proyecto"
    )
    tareas: Mapped[list["TareaProyecto"]] = relationship(
        back_populates="proyecto", cascade="all, delete-orphan"
    )
    documentos: Mapped[list["Documento"]] = relationship(
        back_populates="proyecto"
    )


class TareaProyecto(Base):
    """
    @brief Representa la entidad persistente TareaProyecto.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_tarea: Mapped[uuid.UUID]
        id_proyecto: Mapped[uuid.UUID]
        titulo: Mapped[str]
        descripcion: Mapped[str | None]
        estado: Mapped[str]
        fecha_limite: Mapped[date | None]
        proyecto: Mapped['Proyecto']
    """
    __tablename__ = "tareas_proyecto"

    id_tarea: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    id_proyecto: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("proyectos.id_proyecto"), nullable=False
    )
    titulo: Mapped[str] = mapped_column(String(150), nullable=False)
    descripcion: Mapped[str | None] = mapped_column(Text, nullable=True)
    estado: Mapped[str] = mapped_column(String(50), nullable=False)
    fecha_limite: Mapped[date | None] = mapped_column(Date, nullable=True)

    # Relaciones
    proyecto: Mapped["Proyecto"] = relationship(back_populates="tareas")
