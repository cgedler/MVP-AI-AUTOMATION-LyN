"""
@brief Define los modelos SQLAlchemy asociados a __init__.
@author Christopher Gedler
@version 1.0
"""
from app.core.database import Base
from app.models.contacto import Contacto, Prospecto, Cliente, Interaccion
from app.models.oportunidad import OportunidadComercial, Notificacion
from app.models.proyecto import Proyecto, TareaProyecto
from app.models.documento import Documento, DatoDocumento
from app.models.procesamiento import SolicitudProcesamiento, RegistroEjecucion

__all__ = [
    "Base",
    "Contacto",
    "Prospecto",
    "Cliente",
    "Interaccion",
    "OportunidadComercial",
    "Notificacion",
    "Proyecto",
    "TareaProyecto",
    "Documento",
    "DatoDocumento",
    "SolicitudProcesamiento",
    "RegistroEjecucion",
]
