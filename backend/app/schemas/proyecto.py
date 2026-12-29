"""
@brief Define los esquemas Pydantic asociados a proyecto.
@author Christopher Gedler
@version 1.0
"""
from uuid import UUID
from datetime import date
from pydantic import BaseModel, Field, ConfigDict, model_validator


# --- PROYECTO ---
class ProyectoBase(BaseModel):
    """
    @brief Representa el esquema Pydantic ProyectoBase.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_cliente: UUID
        id_oportunidad: UUID
        nombre: str
        descripcion: str | None
        estado: str
        fecha_inicio: date | None
        fecha_fin: date | None
    """
    id_cliente: UUID
    id_oportunidad: UUID
    nombre: str = Field(..., min_length=1, max_length=150)
    descripcion: str | None = None
    estado: str = Field(..., min_length=1, max_length=50)
    fecha_inicio: date | None = None
    fecha_fin: date | None = None

    @model_validator(mode="after")
    def validar_fechas(self):
        """
        @brief Valida el valor según la regla definida por el esquema.
        @return Resultado devuelto por la operación.
        @throws ValueError
        @author Christopher Gedler
        @version 1.0
        """
        if (
            self.fecha_inicio
            and self.fecha_fin
            and self.fecha_fin < self.fecha_inicio
        ):
            raise ValueError(
                "fecha_fin no puede ser anterior a fecha_inicio"
            )
        return self


class ProyectoCreate(ProyectoBase):
    """
    @brief Representa el esquema Pydantic ProyectoCreate.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class ProyectoUpdate(BaseModel):
    """
    @brief Representa el esquema Pydantic ProyectoUpdate.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        nombre: str | None
        descripcion: str | None
        estado: str | None
        fecha_inicio: date | None
        fecha_fin: date | None
    """
    nombre: str | None = Field(default=None, min_length=1, max_length=150)
    descripcion: str | None = None
    estado: str | None = Field(default=None, min_length=1, max_length=50)
    fecha_inicio: date | None = None
    fecha_fin: date | None = None

    @model_validator(mode="after")
    def validar_fechas(self):
        """
        @brief Valida el valor según la regla definida por el esquema.
        @return Resultado devuelto por la operación.
        @throws ValueError
        @author Christopher Gedler
        @version 1.0
        """
        if (
            self.fecha_inicio
            and self.fecha_fin
            and self.fecha_fin < self.fecha_inicio
        ):
            raise ValueError(
                "fecha_fin no puede ser anterior a fecha_inicio"
            )
        return self


class ProyectoResponse(ProyectoBase):
    """
    @brief Representa el esquema Pydantic ProyectoResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_proyecto: UUID
    """
    id_proyecto: UUID

    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="after")
    def validar_fechas(self):
        """
        @brief Valida el valor según la regla definida por el esquema.
        @return Resultado devuelto por la operación.
        @throws ValueError
        @author Christopher Gedler
        @version 1.0
        """
        if (
            self.fecha_inicio
            and self.fecha_fin
            and self.fecha_fin < self.fecha_inicio
        ):
            raise ValueError(
                "fecha_fin no puede ser anterior a fecha_inicio"
            )
        return self


# --- TAREA PROYECTO ---
class TareaBase(BaseModel):
    """
    @brief Representa el esquema Pydantic TareaBase.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_proyecto: UUID
        titulo: str
        descripcion: str | None
        estado: str
        fecha_limite: date | None
    """
    id_proyecto: UUID
    titulo: str = Field(..., max_length=150)
    descripcion: str | None = None
    estado: str = Field(..., max_length=50)
    fecha_limite: date | None = None


class TareaCreate(TareaBase):
    """
    @brief Representa el esquema Pydantic TareaCreate.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class TareaUpdate(BaseModel):
    """
    @brief Representa el esquema Pydantic TareaUpdate.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        titulo: str | None
        descripcion: str | None
        estado: str | None
        fecha_limite: date | None
    """
    titulo: str | None = Field(default=None, max_length=150)
    descripcion: str | None = None
    estado: str | None = Field(default=None, max_length=50)
    fecha_limite: date | None = None


class TareaResponse(TareaBase):
    """
    @brief Representa el esquema Pydantic TareaResponse.
    @author Christopher Gedler
    @version 1.0
    
    Atributos:
        id_tarea: UUID
    """
    id_tarea: UUID

    model_config = ConfigDict(from_attributes=True)
