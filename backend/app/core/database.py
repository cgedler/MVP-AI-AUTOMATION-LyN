"""
@brief Contiene utilidades centrales de database.
@author Christopher Gedler
@version 1.0
"""
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app.core.config import get_database_url

load_dotenv()

engine = create_engine(get_database_url())
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """
    @brief Define la clase base declarativa para los modelos SQLAlchemy.
    @author Christopher Gedler
    @version 1.0
    """
    pass
