"""
@brief Contiene utilidades centrales de config.
@author Christopher Gedler
@version 1.0
"""
import os


def get_database_url() -> str:
    """
    @brief Obtiene database url.
    @return Resultado de tipo str.
    @throws RuntimeError
    @author Christopher Gedler
    @version 1.0
    """
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise RuntimeError(
            "DATABASE_URL no esta configurada. "
            "Definela antes de iniciar la aplicacion."
        )
    return database_url