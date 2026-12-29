"""Pruebas unitarias para schemas Pydantic y reglas Lead Scoring."""

from decimal import Decimal
from uuid import uuid4

import pytest
from pydantic import ValidationError

from app.schemas.contacto import ContactoCreate
from app.schemas.documento import DocumentoCreate
from app.schemas.oportunidad import EvaluacionOportunidad, OportunidadCreate
from app.schemas.procesamiento import EjecucionCreate, SolicitudCreate
from app.schemas.proyecto import ProyectoCreate
from app.services.oportunidad_scoring import evaluar_oportunidad, puntos_por_presupuesto


def test_SCH_CON_01_contacto_acepta_longitudes_borde():
    """ID: SCH-CON-01 — acepta mínimos y máximos declarados por el schema."""
    data = ContactoCreate(
        nombre="A",
        telefono="1" * 50,
        email="qa@example.com",
    )
    assert data.nombre == "A"
    assert len(data.telefono) == 50


def test_SCH_CON_02_contacto_rechaza_nombre_vacio_y_email_invalido():
    """ID: SCH-CON-02 — nombre obligatorio y EmailStr deben ser válidos."""
    with pytest.raises(ValidationError):
        ContactoCreate(nombre="", email="no-es-correo")


def test_SCH_DOC_01_documento_requiere_asociacion():
    """ID: SCH-DOC-01 — asociación requerida por DocumentoBase."""
    data = DocumentoCreate(
        id_oportunidad=uuid4(),
        tipo="factura",
        nombre_archivo="factura.pdf",
        ruta_archivo="/tmp/factura.pdf",
        estado_procesamiento="pendiente",
    )
    assert data.id_oportunidad is not None
    with pytest.raises(ValidationError):
        DocumentoCreate(
            tipo="factura",
            nombre_archivo="factura.pdf",
            ruta_archivo="/tmp/factura.pdf",
            estado_procesamiento="pendiente",
        )


def test_SCH_OPP_01_oportunidad_recorta_textos():
    """ID: SCH-OPP-01 — el validator recorta campos de texto configurados."""
    data = OportunidadCreate(
        id_contacto=uuid4(),
        tipo_reforma="  Cocina  ",
        estado=" NUEVA ",
    )
    assert data.tipo_reforma == "Cocina"
    assert data.estado == "NUEVA"


def test_SCH_OPP_02_puntuacion_presupuesto_limites():
    """ID: SCH-OPP-02 — acepta puntaje 100 y no permite puntaje >100 o monto negativo."""
    assert OportunidadCreate(
        id_contacto=uuid4(), estado="NUEVA", puntuacion=100
    ).puntuacion == 100
    with pytest.raises(ValidationError):
        OportunidadCreate(id_contacto=uuid4(), estado="NUEVA", puntuacion=101)
    with pytest.raises(ValidationError):
        EvaluacionOportunidad(presupuesto_estimado=Decimal("-0.01"))


def test_SCH_PRO_01_fechas_iguales_validas_y_orden_invertido_invalido():
    """ID: SCH-PRO-01 — fechas iguales pasan; fin anterior al inicio falla."""
    data = ProyectoCreate(
        id_cliente=uuid4(),
        id_oportunidad=uuid4(),
        nombre="Obra",
        estado="ACTIVO",
        fecha_inicio="2025-01-01",
        fecha_fin="2025-01-01",
    )
    assert data.fecha_inicio == data.fecha_fin
    with pytest.raises(ValidationError):
        ProyectoCreate(
            id_cliente=uuid4(),
            id_oportunidad=uuid4(),
            nombre="Obra",
            estado="ACTIVO",
            fecha_inicio="2025-01-02",
            fecha_fin="2025-01-01",
        )


def test_SCH_PROC_01_intento_minimo_y_campos_requeridos():
    """ID: SCH-PROC-01 — acepta intento 1 y rechaza cero/cadena requerida vacía."""
    valid = EjecucionCreate(id_solicitud=uuid4(), estado="EN_PROCESO")
    assert valid.numero_intento == 1
    with pytest.raises(ValidationError):
        EjecucionCreate(
            id_solicitud=uuid4(),
            numero_intento=0,
            estado="EN_PROCESO",
        )
    with pytest.raises(ValidationError):
        SolicitudCreate(
            evento_externo_id="",
            tipo_evento="factura",
            origen="webhook",
            estado="RECIBIDA",
        )


def test_SCR_01_presupuesto_calcula_puntos_en_umbral():
    """ID: SCR-01 — prueba umbrales exactos y valores inmediatamente inferiores."""
    values = [
        ("0", 0),
        ("0.01", 10),
        ("9999.99", 10),
        ("10000", 20),
        ("19999.99", 20),
        ("20000", 30),
        ("39999.99", 30),
        ("40000", 40),
    ]
    assert [
        puntos_por_presupuesto(Decimal(amount)) for amount, _ in values
    ] == [expected for _, expected in values]


def test_SCR_02_scoring_prioridades_y_tope():
    """ID: SCR-02 — verifica baja, alta, disparadores de texto y tope 100."""
    low = evaluar_oportunidad(EvaluacionOportunidad())
    assert (low.puntuacion, low.prioridad, low.estado) == (0, "BAJA", "NUEVA")

    top = evaluar_oportunidad(
        EvaluacionOportunidad(
            presupuesto_estimado=Decimal("40000"),
            tipo_reforma="Integral",
            descripcion="Reforma total urgente " + ("x" * 80),
        )
    )
    assert top.puntuacion == 100
    assert top.prioridad == "ALTA"
    assert top.estado == "CALIFICADA"
