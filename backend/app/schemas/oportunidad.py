"""
@brief Define los esquemas Pydantic asociados a oportunidad.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict, field_validator


# --- OPORTUNIDAD COMERCIAL ---
class OportunidadBase(BaseModel):
    """
    @brief Representa el esquema Pydantic OportunidadBase.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_contacto: UUID
        id_solicitud: UUID | None
        descripcion: str | None
        tipo_reforma: str | None
        presupuesto_estimado: Decimal | None
        puntuacion: int | None
        prioridad: str | None
        estado: str
    """
    id_contacto: UUID
    id_solicitud: UUID | None = None
    descripcion: str | None = None
    tipo_reforma: str | None = Field(default=None, min_length=1, max_length=100)
    presupuesto_estimado: Decimal | None = Field(
        default=None, max_digits=12, decimal_places=2, ge=0
    )
    puntuacion: int | None = Field(default=None, ge=0, le=100)
    prioridad: str | None = Field(default=None, min_length=1, max_length=50)
    estado: str = Field(..., min_length=1, max_length=50)

    @field_validator("descripcion", "tipo_reforma", "estado", "prioridad")
    @classmethod
    def no_vacios(cls, value):
        """
        @brief Valida el valor según la regla definida por el esquema.
        @param value Valor que será validado.
        @return Resultado devuelto por la operación.
        @throws ValueError
        @author Christopher Gedler
        @version 1.0
        """
        if value is not None and not value.strip():
            raise ValueError("El campo no puede estar vacio")
        return value.strip() if value is not None else None


class OportunidadCreate(OportunidadBase):
    """
    @brief Representa el esquema Pydantic OportunidadCreate.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class OportunidadUpdate(BaseModel):
    """
    @brief Representa el esquema Pydantic OportunidadUpdate.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_solicitud: UUID | None
        descripcion: str | None
        tipo_reforma: str | None
        presupuesto_estimado: Decimal | None
        puntuacion: int | None
        prioridad: str | None
        estado: str | None
    """
    id_solicitud: UUID | None = None
    descripcion: str | None = None
    tipo_reforma: str | None = Field(default=None, min_length=1, max_length=100)
    presupuesto_estimado: Decimal | None = Field(
        default=None, max_digits=12, decimal_places=2, ge=0
    )
    puntuacion: int | None = Field(default=None, ge=0, le=100)
    prioridad: str | None = Field(default=None, min_length=1, max_length=50)
    estado: str | None = Field(default=None, min_length=1, max_length=50)

    @field_validator("descripcion", "tipo_reforma", "estado", "prioridad")
    @classmethod
    def no_vacios(cls, value):
        """
        @brief Valida el valor según la regla definida por el esquema.
        @param value Valor que será validado.
        @return Resultado devuelto por la operación.
        @throws ValueError
        @author Christopher Gedler
        @version 1.0
        """
        if value is not None and not value.strip():
            raise ValueError("El campo no puede estar vacio")
        return value.strip() if value is not None else None


class OportunidadResponse(OportunidadBase):
    """
    @brief Representa el esquema Pydantic OportunidadResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_oportunidad: UUID
        fecha_creacion: datetime
    """
    id_oportunidad: UUID
    fecha_creacion: datetime

    model_config = ConfigDict(from_attributes=True)


class EvaluacionOportunidad(BaseModel):
    """
    @brief Define la clase EvaluacionOportunidad.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        descripcion: str | None
        tipo_reforma: str | None
        presupuesto_estimado: Decimal | None
    """
    descripcion: str | None = None
    tipo_reforma: str | None = Field(default=None, max_length=100)
    presupuesto_estimado: Decimal | None = Field(
        default=None,
        max_digits=12,
        decimal_places=2,
        ge=0,
    )


class EvaluacionOportunidadResponse(BaseModel):
    """
    @brief Representa el esquema Pydantic EvaluacionOportunidadResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        puntuacion: int
        prioridad: str
        estado: str
    """
    puntuacion: int = Field(..., ge=0, le=100)
    prioridad: str
    estado: str


class NotificacionAutomaticaRequest(BaseModel):
    """
    @brief Representa el esquema Pydantic NotificacionAutomaticaRequest.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        canal: str | None
        destinatario: str | None
    """
    canal: str | None = Field(default=None, max_length=50)
    destinatario: str | None = Field(default=None, max_length=150)


# --- NOTIFICACION ---
class NotificacionBase(BaseModel):
    """
    @brief Representa el esquema Pydantic NotificacionBase.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_oportunidad: UUID
        canal: str
        destinatario: str
        estado: str
    """
    id_oportunidad: UUID
    canal: str = Field(..., max_length=50)
    destinatario: str = Field(..., max_length=150)
    estado: str = Field(..., max_length=50)


class NotificacionCreate(NotificacionBase):
    """
    @brief Representa el esquema Pydantic NotificacionCreate.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class NotificacionUpdate(BaseModel):
    """
    @brief Representa el esquema Pydantic NotificacionUpdate.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        canal: str | None
        destinatario: str | None
        estado: str | None
    """
    canal: str | None = Field(default=None, max_length=50)
    destinatario: str | None = Field(default=None, max_length=150)
    estado: str | None = Field(default=None, max_length=50)


class NotificacionResponse(NotificacionBase):
    """
    @brief Representa el esquema Pydantic NotificacionResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_notificacion: UUID
        fecha_creacion: datetime
    """
    id_notificacion: UUID
    fecha_creacion: datetime

    model_config = ConfigDict(from_attributes=True)
