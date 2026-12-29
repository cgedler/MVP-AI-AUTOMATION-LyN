"""Pruebas HTTP de endpoints que no necesitan persistencia externa."""

from uuid import uuid4

from fastapi.testclient import TestClient

from app.core.exceptions import NotFoundError
from app.main import app
from app.api.v1.endpoints import contacto as contacto_endpoint
from app.api.v1.endpoints import procesamiento as procesamiento_endpoint


client = TestClient(app)


def test_API_01_health_check():
    """ID: API-01 — endpoint de salud responde estado operativo."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_API_02_lead_scoring_http():
    """ID: API-02 — el endpoint HTTP usa la regla visible de puntuación."""
    response = client.post(
        "/api/v1/oportunidades/evaluar",
        json={"presupuesto_estimado": "40000", "tipo_reforma": "cocina"},
    )
    assert response.status_code == 200
    assert response.json() == {
        "puntuacion": 55,
        "prioridad": "MEDIA",
        "estado": "CALIFICADA",
    }


def test_API_03_query_limit_fuera_del_rango():
    """ID: API-03 — `Query(ge=1)` rechaza limit=0."""
    response = client.get("/api/v1/contactos/?limit=0")
    assert response.status_code == 422
    assert any(item["loc"][-1] == "limit" for item in response.json()["detail"])


def test_API_04_not_found_se_traduce_a_http_404(monkeypatch):
    """ID: API-04 — handler global traduce NotFoundError a status 404."""

    class MissingContactService:
        def obtener_contacto(self, db, id_contacto):
            raise NotFoundError("Contacto no encontrado")

    monkeypatch.setattr(contacto_endpoint, "service", MissingContactService())
    response = client.get(f"/api/v1/contactos/{uuid4()}")
    assert response.status_code == 404
    assert response.json() == {"detail": "Contacto no encontrado"}


def test_API_05_lista_ejecuciones_con_paginacion(monkeypatch):
    """ID: API-05 — expone el listado paginado de ejecuciones."""

    id_solicitud = uuid4()
    id_ejecucion = uuid4()

    class ProcesamientoServiceStub:
        def listar_ejecuciones(self, db, skip=0, limit=100):
            assert skip == 5
            assert limit == 10
            return [{
                "id_ejecucion": id_ejecucion,
                "id_solicitud": id_solicitud,
                "numero_intento": 1,
                "estado": "ERROR",
                "mensaje_error": "Falla simulada",
                "fecha_fin": "2026-12-28T20:00:00",
                "fecha_inicio": "2026-12-28T19:59:00",
            }]

    monkeypatch.setattr(
        procesamiento_endpoint,
        "service",
        ProcesamientoServiceStub(),
    )

    response = client.get(
        "/api/v1/procesamientos/ejecuciones?skip=5&limit=10"
    )

    assert response.status_code == 200
    assert response.json()[0]["id_ejecucion"] == str(id_ejecucion)
