"""
@brief Define los esquemas Pydantic asociados a contacto.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, ConfigDict


# --- CONTACTO ---
class ContactoBase(BaseModel):
    """
    @brief Representa el esquema Pydantic ContactoBase.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        nombre: str
        telefono: str | None
        email: EmailStr | None
    """
    nombre: str = Field(..., min_length=1, max_length=150)
    telefono: str | None = Field(default=None, max_length=50)
    email: EmailStr | None = None


class ContactoCreate(ContactoBase):
    """
    @brief Representa el esquema Pydantic ContactoCreate.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class ContactoUpdate(BaseModel):
    """
    @brief Representa el esquema Pydantic ContactoUpdate.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        nombre: str | None
        telefono: str | None
        email: EmailStr | None
    """
    nombre: str | None = Field(default=None, min_length=1, max_length=150)
    telefono: str | None = Field(default=None, max_length=50)
    email: EmailStr | None = None


class ContactoResponse(ContactoBase):
    """
    @brief Representa el esquema Pydantic ContactoResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_contacto: UUID
        fecha_registro: datetime
    """
    id_contacto: UUID
    fecha_registro: datetime

    model_config = ConfigDict(from_attributes=True)


# --- PROSPECTO ---
class ProspectoBase(BaseModel):
    """
    @brief Representa el esquema Pydantic ProspectoBase.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_contacto: UUID
        estado: str
    """
    id_contacto: UUID
    estado: str = Field(..., max_length=50)


class ProspectoCreate(ProspectoBase):
    """
    @brief Representa el esquema Pydantic ProspectoCreate.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class ProspectoUpdate(BaseModel):
    """
    @brief Representa el esquema Pydantic ProspectoUpdate.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        estado: str | None
    """
    estado: str | None = Field(default=None, max_length=50)


class ProspectoResponse(ProspectoBase):
    """
    @brief Representa el esquema Pydantic ProspectoResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_prospecto: UUID
        fecha_alta: datetime
    """
    id_prospecto: UUID
    fecha_alta: datetime

    model_config = ConfigDict(from_attributes=True)


# --- CLIENTE ---
class ClienteBase(BaseModel):
    """
    @brief Representa el esquema Pydantic ClienteBase.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_contacto: UUID
        estado: str
    """
    id_contacto: UUID
    estado: str = Field(..., max_length=50)


class ClienteCreate(ClienteBase):
    """
    @brief Representa el esquema Pydantic ClienteCreate.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class ClienteUpdate(BaseModel):
    """
    @brief Representa el esquema Pydantic ClienteUpdate.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        estado: str | None
    """
    estado: str | None = Field(default=None, max_length=50)


class ClienteResponse(ClienteBase):
    """
    @brief Representa el esquema Pydantic ClienteResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_cliente: UUID
        fecha_alta: datetime
    """
    id_cliente: UUID
    fecha_alta: datetime

    model_config = ConfigDict(from_attributes=True)


# --- INTERACCION ---
class InteraccionBase(BaseModel):
    """
    @brief Representa el esquema Pydantic InteraccionBase.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_contacto: UUID
        canal: str
        mensaje: str
    """
    id_contacto: UUID
    canal: str = Field(..., max_length=50)
    mensaje: str


class InteraccionCreate(InteraccionBase):
    """
    @brief Representa el esquema Pydantic InteraccionCreate.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class InteraccionUpdate(BaseModel):
    """
    @brief Representa el esquema Pydantic InteraccionUpdate.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        canal: str | None
        mensaje: str | None
    """
    canal: str | None = Field(default=None, max_length=50)
    mensaje: str | None = None


class InteraccionResponse(InteraccionBase):
    """
    @brief Representa el esquema Pydantic InteraccionResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_interaccion: UUID
        fecha: datetime
    """
    id_interaccion: UUID
    fecha: datetime

    model_config = ConfigDict(from_attributes=True)
