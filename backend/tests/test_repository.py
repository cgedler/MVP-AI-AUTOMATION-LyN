"""Pruebas SQLite en memoria de las operaciones genéricas de BaseRepository."""

from typing import Any

from pydantic import BaseModel
from sqlalchemy import Integer, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

from app.repositories.base import BaseRepository


class RepoBase(DeclarativeBase):
    pass


class RepoRecord(RepoBase):
    __tablename__ = "test_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)


class RecordCreate(BaseModel):
    name: str


class RecordUpdate(BaseModel):
    name: str | None = None


class RecordRepository(BaseRepository[RepoRecord, RecordCreate, RecordUpdate]):
    def __init__(self):
        super().__init__(RepoRecord)


def _session() -> tuple[Any, Session]:
    engine = create_engine("sqlite+pysqlite:///:memory:")
    RepoBase.metadata.create_all(engine)
    return engine, Session(engine, expire_on_commit=False)


def test_REPO_01_create_get_y_paginacion():
    """ID: REPO-01 — create/get/get_multi funcionan sobre SQLite en memoria."""
    engine, db = _session()
    try:
        repo = RecordRepository()
        first = repo.create(db, obj_in=RecordCreate(name="uno"))
        repo.create(db, obj_in=RecordCreate(name="dos"))
        assert repo.get(db, first.id).name == "uno"
        assert [item.name for item in repo.get_multi(db, skip=1, limit=1)] == ["dos"]
        assert repo.get(db, 999) is None
    finally:
        db.close()
        engine.dispose()


def test_REPO_02_update_parcial_ignora_claves_desconocidas():
    """ID: REPO-02 — update usa solo los campos del patch y atributos existentes."""
    engine, db = _session()
    try:
        repo = RecordRepository()
        record = repo.create(db, obj_in=RecordCreate(name="original"))
        updated = repo.update(
            db,
            db_obj=record,
            obj_in={"name": "actualizado", "campo_ajeno": "no se asigna"},
        )
        assert updated.name == "actualizado"
        assert not hasattr(updated, "campo_ajeno")
    finally:
        db.close()
        engine.dispose()


def test_REPO_03_delete_existente_y_ausente():
    """ID: REPO-03 — delete retorna el objeto borrado o None si no existe."""
    engine, db = _session()
    try:
        repo = RecordRepository()
        record = repo.create(db, obj_in=RecordCreate(name="borrar"))
        assert repo.delete(db, id=record.id).name == "borrar"
        assert repo.get(db, record.id) is None
        assert repo.delete(db, id=999) is None
    finally:
        db.close()
        engine.dispose()
