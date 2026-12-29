"""
@brief Define los esquemas Pydantic asociados a documento.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID
from datetime import datetime, date
from decimal import Decimal
from typing import Any
from pydantic import BaseModel, Field, ConfigDict, model_validator


# --- DOCUMENTO ---
class DocumentoBase(BaseModel):
    """
    @brief Representa el esquema Pydantic DocumentoBase.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_proyecto: UUID | None
        id_oportunidad: UUID | None
        tipo: str
        nombre_archivo: str
        ruta_archivo: str
        hash_archivo: str | None
        estado_procesamiento: str
    """
    id_proyecto: UUID | None = None
    id_oportunidad: UUID | None = None
    tipo: str = Field(..., min_length=1, max_length=50)
    nombre_archivo: str = Field(..., min_length=1, max_length=255)
    ruta_archivo: str = Field(..., min_length=1, max_length=500)
    hash_archivo: str | None = Field(default=None, max_length=128)
    estado_procesamiento: str = Field(..., min_length=1, max_length=50)

    @model_validator(mode="after")
    def validar_asociacion(self):
        """
        @brief Valida el valor según la regla definida por el esquema.
        @return Resultado devuelto por la operación.
        @throws ValueError
        @author Christopher Gedler
        @version 1.0
        """
        if not self.id_proyecto and not self.id_oportunidad:
            raise ValueError(
                "El documento debe asociarse a un proyecto o a una oportunidad"
            )
        return self


class DocumentoCreate(DocumentoBase):
    """
    @brief Representa el esquema Pydantic DocumentoCreate.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class DocumentoUpdate(BaseModel):
    """
    @brief Representa el esquema Pydantic DocumentoUpdate.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_proyecto: UUID | None
        id_oportunidad: UUID | None
        tipo: str | None
        nombre_archivo: str | None
        ruta_archivo: str | None
        hash_archivo: str | None
        estado_procesamiento: str | None
    """
    id_proyecto: UUID | None = None
    id_oportunidad: UUID | None = None
    tipo: str | None = Field(default=None, max_length=50)
    nombre_archivo: str | None = Field(default=None, max_length=255)
    ruta_archivo: str | None = Field(default=None, max_length=500)
    hash_archivo: str | None = Field(default=None, max_length=128)
    estado_procesamiento: str | None = Field(default=None, max_length=50)


class DocumentoResponse(DocumentoBase):
    """
    @brief Representa el esquema Pydantic DocumentoResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_documento: UUID
        fecha_carga: datetime
    """
    id_documento: UUID
    fecha_carga: datetime

    model_config = ConfigDict(from_attributes=True)


# --- DATO DOCUMENTO ---
class DatoDocumentoBase(BaseModel):
    """
    @brief Representa el esquema Pydantic DatoDocumentoBase.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_documento: UUID
        numero_documento: str | None
        emisor: str | None
        fecha_emision: date | None
        base_imponible: Decimal | None
        impuestos: Decimal | None
        total: Decimal | None
        datos_extraidos: dict[str, Any] | None
    """
    id_documento: UUID
    numero_documento: str | None = Field(default=None, max_length=100)
    emisor: str | None = Field(default=None, max_length=150)
    fecha_emision: date | None = None
    base_imponible: Decimal | None = Field(
        default=None, max_digits=12, decimal_places=2, ge=0
    )
    impuestos: Decimal | None = Field(
        default=None, max_digits=12, decimal_places=2, ge=0
    )
    total: Decimal | None = Field(
        default=None, max_digits=12, decimal_places=2, ge=0
    )
    datos_extraidos: dict[str, Any] | None = None


class DatoDocumentoCreate(DatoDocumentoBase):
    """
    @brief Representa el esquema Pydantic DatoDocumentoCreate.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class DatoDocumentoUpdate(BaseModel):
    """
    @brief Representa el esquema Pydantic DatoDocumentoUpdate.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        numero_documento: str | None
        emisor: str | None
        fecha_emision: date | None
        base_imponible: Decimal | None
        impuestos: Decimal | None
        total: Decimal | None
        datos_extraidos: dict[str, Any] | None
    """
    numero_documento: str | None = Field(default=None, max_length=100)
    emisor: str | None = Field(default=None, max_length=150)
    fecha_emision: date | None = None
    base_imponible: Decimal | None = Field(
        default=None, max_digits=12, decimal_places=2
    )
    impuestos: Decimal | None = Field(default=None, max_digits=12, decimal_places=2)
    total: Decimal | None = Field(default=None, max_digits=12, decimal_places=2)
    datos_extraidos: dict[str, Any] | None = None


class DatoDocumentoResponse(DatoDocumentoBase):
    """
    @brief Representa el esquema Pydantic DatoDocumentoResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_dato: UUID
    """
    id_dato: UUID

    model_config = ConfigDict(from_attributes=True)
