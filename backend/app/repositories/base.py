"""
@brief Define repositorios de acceso a datos para base.
@author Christopher Gedler
@version 1.0
"""
from typing import Generic, TypeVar, Type, Any
from uuid import UUID
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import DeclarativeBase, Session

# Definición de tipos genéricos para el Modelo SQLAlchemy y los Schemas Pydantic
ModelType = TypeVar("ModelType", bound=DeclarativeBase)
CreateSchemaType = TypeVar("CreateSchemaType", bound=BaseModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=BaseModel)


class BaseRepository(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    """
    @brief Proporciona operaciones de persistencia para Base.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self, model: Type[ModelType]):
        """
        @brief Inicializa una instancia de BaseRepository.
        @param model Clase del modelo SQLAlchemy administrado por el repositorio.
        """
        self.model = model

    def get(self, db: Session, id: UUID) -> ModelType | None:
        """
        @brief Obtiene el recurso correspondiente.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id Identificador único del registro.
        @return Resultado de tipo ModelType | None.
        @author Christopher Gedler
        @version 1.0
        """
        return db.get(self.model, id)

    def get_multi(
        self, db: Session, *, skip: int = 0, limit: int = 100
    ) -> list[ModelType]:
        """
        @brief Obtiene multi.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param skip Cantidad de registros que se omiten al consultar.
        @param limit Cantidad máxima de registros a devolver.
        @return Resultado de tipo list[ModelType].
        @author Christopher Gedler
        @version 1.0
        """
        stmt = select(self.model).offset(skip).limit(limit)
        return list(db.scalars(stmt).all())

    def create(self, db: Session, *, obj_in: CreateSchemaType) -> ModelType:
        """
        @brief Implementa la operación create.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param obj_in Objeto de entrada que contiene los datos a persistir.
        @return Resultado de tipo ModelType.
        @author Christopher Gedler
        @version 1.0
        """
        obj_in_data = obj_in.model_dump()
        db_obj = self.model(**obj_in_data)
        db.add(db_obj)
        db.flush()
        db.refresh(db_obj)
        return db_obj

    def update(
        self,
        db: Session,
        *,
        db_obj: ModelType,
        obj_in: UpdateSchemaType | dict[str, Any],
    ) -> ModelType:
        """
        @brief Implementa la operación update.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param db_obj Instancia existente que se actualizará.
        @param obj_in Objeto de entrada que contiene los datos a persistir.
        @return Resultado de tipo ModelType.
        @author Christopher Gedler
        @version 1.0
        """
        if isinstance(obj_in, dict):
            update_data = obj_in
        else:
            # exclude_unset=True ignora los campos que no fueron enviados en el PATCH/PUT
            update_data = obj_in.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            if hasattr(db_obj, field):
                setattr(db_obj, field, value)

        db.add(db_obj)
        db.flush()
        db.refresh(db_obj)
        return db_obj

    def delete(self, db: Session, *, id: UUID) -> ModelType | None:
        """
        @brief Implementa la operación delete.
        @param db Sesión de SQLAlchemy utilizada para acceder a la base de datos.
        @param id Identificador único del registro.
        @return Resultado de tipo ModelType | None.
        @author Christopher Gedler
        @version 1.0
        """
        obj = db.get(self.model, id)
        if obj:
            db.delete(obj)
            db.flush()
        return obj
