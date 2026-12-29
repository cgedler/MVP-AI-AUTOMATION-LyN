"""
@brief Define los esquemas Pydantic asociados a procesamiento.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID
from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict


# --- SOLICITUD PROCESAMIENTO ---
class SolicitudBase(BaseModel):
    """
    @brief Representa el esquema Pydantic SolicitudBase.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        evento_externo_id: str
        tipo_evento: str
        origen: str
        estado: str
    """
    evento_externo_id: str = Field(..., min_length=1, max_length=150)
    tipo_evento: str = Field(..., min_length=1, max_length=100)
    origen: str = Field(..., min_length=1, max_length=100)
    estado: str = Field(..., min_length=1, max_length=50)


class SolicitudCreate(SolicitudBase):
    """
    @brief Representa el esquema Pydantic SolicitudCreate.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class SolicitudUpdate(BaseModel):
    """
    @brief Representa el esquema Pydantic SolicitudUpdate.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        tipo_evento: str | None
        origen: str | None
        estado: str | None
    """
    tipo_evento: str | None = Field(default=None, max_length=100)
    origen: str | None = Field(default=None, max_length=100)
    estado: str | None = Field(default=None, max_length=50)


class SolicitudResponse(SolicitudBase):
    """
    @brief Representa el esquema Pydantic SolicitudResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_solicitud: UUID
        fecha_recepcion: datetime
    """
    id_solicitud: UUID
    fecha_recepcion: datetime

    model_config = ConfigDict(from_attributes=True)


# --- REGISTRO EJECUCION ---
class EjecucionBase(BaseModel):
    """
    @brief Representa el esquema Pydantic EjecucionBase.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_solicitud: UUID
        numero_intento: int
        estado: str
        mensaje_error: str | None
        fecha_fin: datetime | None
    """
    id_solicitud: UUID
    numero_intento: int = Field(default=1, ge=1)
    estado: str = Field(..., max_length=50)
    mensaje_error: str | None = None
    fecha_fin: datetime | None = None


class EjecucionCreate(EjecucionBase):
    """
    @brief Representa el esquema Pydantic EjecucionCreate.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class EjecucionUpdate(BaseModel):
    """
    @brief Representa el esquema Pydantic EjecucionUpdate.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        numero_intento: int | None
        estado: str | None
        mensaje_error: str | None
        fecha_fin: datetime | None
    """
    numero_intento: int | None = Field(default=None, ge=1)
    estado: str | None = Field(default=None, max_length=50)
    mensaje_error: str | None = None
    fecha_fin: datetime | None = None


class EjecucionResponse(EjecucionBase):
    """
    @brief Representa el esquema Pydantic EjecucionResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_ejecucion: UUID
        fecha_inicio: datetime
    """
    id_ejecucion: UUID
    fecha_inicio: datetime

    model_config = ConfigDict(from_attributes=True)
