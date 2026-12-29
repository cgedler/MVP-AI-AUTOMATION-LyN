"""
@brief Contiene la implementación del módulo deps.
@author Christopher Gedler
@version 1.0
"""
from typing import Generator
from sqlalchemy.orm import Session
from app.core.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    @brief Proporciona una sesión de base de datos para una operación.
    @return Resultado de tipo Generator[Session, None, None].
    @author Christopher Gedler
    @version 1.0
    """
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()
