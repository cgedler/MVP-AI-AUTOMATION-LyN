"""Comprobaciones de metadata declarativa de modelos SQLAlchemy."""

from app.models.contacto import Cliente, Contacto, Prospecto
from app.models.documento import DatoDocumento, Documento
from app.models.oportunidad import Notificacion, OportunidadComercial
from app.models.proyecto import Proyecto


def test_MOD_01_restricciones_unicas_en_modelos():
    """ID: MOD-01 — metadata declara unicidad para vínculos/valores protegidos."""
    assert Contacto.__table__.c.email.unique is True
    assert Prospecto.__table__.c.id_contacto.unique is True
    assert Cliente.__table__.c.id_contacto.unique is True
    assert OportunidadComercial.__table__.c.id_solicitud.unique is True
    assert Proyecto.__table__.c.id_oportunidad.unique is True
    assert Documento.__table__.c.hash_archivo.unique is True
    assert DatoDocumento.__table__.c.id_documento.unique is True

    unique_sets = {
        frozenset(column.name for column in constraint.columns)
        for constraint in Notificacion.__table__.constraints
        if constraint.__class__.__name__ == "UniqueConstraint"
    }
    assert frozenset(
        {"id_oportunidad", "canal", "destinatario", "estado"}
    ) in unique_sets
