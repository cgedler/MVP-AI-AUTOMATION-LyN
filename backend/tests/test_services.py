"""Pruebas de reglas de servicio con Session y repositorios simulados."""

from types import SimpleNamespace
from unittest.mock import Mock
from uuid import uuid4

import pytest

from app.core.exceptions import ConflictError, NotFoundError
from app.models.contacto import Cliente, Contacto
from app.models.documento import Documento
from app.models.oportunidad import OportunidadComercial
from app.models.procesamiento import SolicitudProcesamiento
from app.models.proyecto import Proyecto
from app.schemas.contacto import ContactoCreate
from app.schemas.documento import DocumentoCreate
from app.schemas.oportunidad import OportunidadCreate
from app.schemas.procesamiento import EjecucionCreate, SolicitudCreate
from app.schemas.proyecto import ProyectoCreate, TareaCreate
from app.services.contacto_service import ContactoService
from app.services.documento_service import DocumentoService
from app.services.oportunidad_service import OportunidadService
from app.services.procesamiento_service import ProcesamientoService
from app.services.proyecto_service import ProyectoService


class FakeDB:
    """Sustituto mínimo de Session para llamadas db.get en las reglas de servicio."""

    def __init__(self, values=None):
        self.values = values or {}

    def get(self, model, key):
        return self.values.get((model, key))


def test_SVC_CON_01_crea_contacto_sin_email_duplicado():
    """ID: SVC-CON-01 — crea contacto cuando la búsqueda no encuentra email."""
    service = ContactoService()
    data = ContactoCreate(nombre="Ada", email="ada@example.com")
    expected = SimpleNamespace(nombre="Ada")
    db = FakeDB()
    service.contacto_repo.get_by_email = Mock(return_value=None)
    service.contacto_repo.create = Mock(return_value=expected)

    assert service.crear_contacto(db, data) is expected
    service.contacto_repo.create.assert_called_once_with(db, obj_in=data)


def test_SVC_CON_02_email_duplicado_y_contacto_ausente():
    """ID: SVC-CON-02 — conflicto por correo repetido y not-found al consultar."""
    service = ContactoService()
    db = FakeDB()
    service.contacto_repo.get_by_email = Mock(return_value=object())
    service.contacto_repo.create = Mock()
    with pytest.raises(ConflictError):
        service.crear_contacto(
            db, ContactoCreate(nombre="Ada", email="ada@example.com")
        )
    service.contacto_repo.create.assert_not_called()

    service.contacto_repo.get = Mock(return_value=None)
    with pytest.raises(NotFoundError):
        service.obtener_contacto(db, uuid4())


def test_SVC_DOC_01_crea_documento_con_oportunidad_existente():
    """ID: SVC-DOC-01 — permite documento asociado a oportunidad existente."""
    service = DocumentoService()
    service.documento_repo.create = Mock()
    opportunity_id = uuid4()
    opportunity = SimpleNamespace(id_oportunidad=opportunity_id)
    db = FakeDB({(OportunidadComercial, opportunity_id): opportunity})
    data = DocumentoCreate(
        id_oportunidad=opportunity_id,
        tipo="factura",
        nombre_archivo="a.pdf",
        ruta_archivo="/a.pdf",
        hash_archivo="hash-a",
        estado_procesamiento="pendiente",
    )
    expected = SimpleNamespace(id_documento=uuid4())
    service.documento_repo.get_by_hash = Mock(return_value=None)
    service.documento_repo.create = Mock(return_value=expected)

    assert service.crear_documento(db, data) is expected
    service.documento_repo.create.assert_called_once_with(db, obj_in=data)


def test_SVC_DOC_02_rechaza_relaciones_incompatibles_y_hash_duplicado():
    """ID: SVC-DOC-02 — valida vínculo proyecto-oportunidad y unicidad de hash."""
    service = DocumentoService()
    service.documento_repo.create = Mock()
    opportunity_id = uuid4()
    project_id = uuid4()
    other_opportunity_id = uuid4()
    db = FakeDB({
        (Proyecto, project_id): SimpleNamespace(
            id_oportunidad=other_opportunity_id
        ),
        (OportunidadComercial, opportunity_id): SimpleNamespace(
            id_oportunidad=opportunity_id
        ),
    })
    mismatched = DocumentoCreate(
        id_proyecto=project_id,
        id_oportunidad=opportunity_id,
        tipo="factura",
        nombre_archivo="a.pdf",
        ruta_archivo="/a.pdf",
        estado_procesamiento="pendiente",
    )
    with pytest.raises(ConflictError):
        service.crear_documento(db, mismatched)

    db = FakeDB({(OportunidadComercial, opportunity_id): object()})
    duplicated = mismatched.model_copy(update={"id_proyecto": None, "hash_archivo": "h"})
    service.documento_repo.get_by_hash = Mock(return_value=object())
    with pytest.raises(ConflictError):
        service.crear_documento(db, duplicated)
    service.documento_repo.create.assert_not_called()


def test_SVC_OPP_01_crea_oportunidad_con_contacto_existente():
    """ID: SVC-OPP-01 — comprueba el contacto y delega creación al repositorio."""
    service = OportunidadService()
    service.oportunidad_repo.create = Mock()
    contact_id = uuid4()
    data = OportunidadCreate(id_contacto=contact_id, estado="NUEVA")
    db = FakeDB({(Contacto, contact_id): SimpleNamespace(id_contacto=contact_id)})
    expected = SimpleNamespace(id_oportunidad=uuid4())
    service.oportunidad_repo.create = Mock(return_value=expected)

    assert service.crear_oportunidad(db, data) is expected
    service.oportunidad_repo.create.assert_called_once_with(db, obj_in=data)


def test_SVC_OPP_02_rechaza_oportunidad_sin_contacto():
    """ID: SVC-OPP-02 — no crea oportunidad para un contacto ausente."""
    service = OportunidadService()
    service.oportunidad_repo.create = Mock()
    data = OportunidadCreate(id_contacto=uuid4(), estado="NUEVA")
    with pytest.raises(NotFoundError):
        service.crear_oportunidad(FakeDB(), data)
    service.oportunidad_repo.create.assert_not_called()


def test_SVC_OPP_03_clasifica_y_guarda_oportunidad():
    """ID: SVC-OPP-03 — sincroniza score/prioridad/estado y refresca sesión."""
    service = OportunidadService()
    opportunity = SimpleNamespace(
        id_oportunidad=uuid4(),
        descripcion="Reforma integral urgente con alcance completo",
        tipo_reforma="cocina",
        presupuesto_estimado=40000,
        puntuacion=None,
        prioridad=None,
        estado="NUEVA",
    )
    service.oportunidad_repo.get = Mock(return_value=opportunity)

    class TrackingDB(FakeDB):
        def __init__(self):
            super().__init__()
            self.added = []
            self.refreshed = []
            self.flush_count = 0

        def add(self, item):
            self.added.append(item)

        def flush(self):
            self.flush_count += 1

        def refresh(self, item):
            self.refreshed.append(item)

    db = TrackingDB()
    result = service.clasificar_oportunidad(db, opportunity.id_oportunidad)
    assert result is opportunity
    assert opportunity.puntuacion == 100
    assert opportunity.prioridad == "ALTA"
    assert opportunity.estado == "CALIFICADA"
    assert db.added == [opportunity]
    assert db.flush_count == 1
    assert db.refreshed == [opportunity]


def test_SVC_PROC_01_crea_solicitud_y_rechaza_evento_repetido():
    """ID: SVC-PROC-01 — permite evento nuevo y rechaza su duplicado."""
    service = ProcesamientoService()
    db = FakeDB()
    data = SolicitudCreate(
        evento_externo_id="evento-1",
        tipo_evento="factura",
        origen="webhook",
        estado="RECIBIDA",
    )
    expected = SimpleNamespace(evento_externo_id="evento-1")
    service.solicitud_repo.get_by_evento_externo = Mock(return_value=None)
    service.solicitud_repo.create = Mock(return_value=expected)
    assert service.registrar_solicitud(db, data) is expected
    service.solicitud_repo.create.assert_called_once_with(db, obj_in=data)

    service.solicitud_repo.get_by_evento_externo.return_value = expected
    with pytest.raises(ConflictError):
        service.registrar_solicitud(db, data)
    assert service.solicitud_repo.create.call_count == 1


def test_SVC_PROC_02_no_registra_ejecucion_sin_solicitud():
    """ID: SVC-PROC-02 — rechaza ejecución si no existe la solicitud origen."""
    service = ProcesamientoService()
    service.solicitud_repo.get = Mock(return_value=None)
    service.ejecucion_repo.create = Mock()
    data = EjecucionCreate(id_solicitud=uuid4(), estado="EN_PROCESO")
    with pytest.raises(NotFoundError):
        service.registrar_ejecucion(FakeDB(), data)
    service.ejecucion_repo.create.assert_not_called()


def test_SVC_PROC_03_lista_ejecuciones_con_paginacion():
    """ID: SVC-PROC-03 — delega el listado paginado de ejecuciones al repositorio."""
    service = ProcesamientoService()
    db = FakeDB()
    expected = [SimpleNamespace(id_ejecucion=uuid4())]
    service.ejecucion_repo.get_multi = Mock(return_value=expected)

    assert service.listar_ejecuciones(db, skip=10, limit=25) is expected
    service.ejecucion_repo.get_multi.assert_called_once_with(
        db, skip=10, limit=25
    )


def test_SVC_PROY_01_crea_proyecto_con_relacion_consistente():
    """ID: SVC-PROY-01 — cliente y oportunidad del mismo contacto permiten crear."""
    service = ProyectoService()
    client_id, opportunity_id, contact_id = uuid4(), uuid4(), uuid4()
    client = SimpleNamespace(id_contacto=contact_id)
    opportunity = SimpleNamespace(id_contacto=contact_id)
    db = FakeDB({
        (Cliente, client_id): client,
        (OportunidadComercial, opportunity_id): opportunity,
    })
    service.proyecto_repo.get_by_oportunidad = Mock(return_value=None)
    expected = SimpleNamespace(id_proyecto=uuid4())
    service.proyecto_repo.create = Mock(return_value=expected)
    data = ProyectoCreate(
        id_cliente=client_id,
        id_oportunidad=opportunity_id,
        nombre="Remodelación",
        estado="ACTIVO",
    )

    assert service.crear_proyecto(db, data) is expected
    service.proyecto_repo.create.assert_called_once_with(db, obj_in=data)


def test_SVC_PROY_02_rechaza_contactos_distintos():
    """ID: SVC-PROY-02 — no permite asociar cliente y oportunidad distintos."""
    service = ProyectoService()
    service.proyecto_repo.create = Mock()
    client_id, opportunity_id = uuid4(), uuid4()
    db = FakeDB({
        (Cliente, client_id): SimpleNamespace(id_contacto=uuid4()),
        (OportunidadComercial, opportunity_id): SimpleNamespace(
            id_contacto=uuid4()
        ),
    })
    data = ProyectoCreate(
        id_cliente=client_id,
        id_oportunidad=opportunity_id,
        nombre="Remodelación",
        estado="ACTIVO",
    )
    with pytest.raises(ConflictError):
        service.crear_proyecto(db, data)
    service.proyecto_repo.create.assert_not_called()


def test_SVC_PROY_03_no_crea_tarea_para_proyecto_ausente():
    """ID: SVC-PROY-03 — valida existencia del proyecto antes de crear tarea."""
    service = ProyectoService()
    service.proyecto_repo.get = Mock(return_value=None)
    service.tarea_repo.create = Mock()
    data = TareaCreate(
        id_proyecto=uuid4(),
        titulo="Inspección",
        estado="PENDIENTE",
    )
    with pytest.raises(NotFoundError):
        service.crear_tarea(FakeDB(), data)
    service.tarea_repo.create.assert_not_called()
