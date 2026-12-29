"""Configuración compartida para las pruebas del backend."""

import os
import sys
from pathlib import Path


BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

# La aplicación solo crea el engine al importar; las pruebas HTTP no se conectan
# a este URL y las pruebas de repositorio crean su propio SQLite en memoria.
os.environ.setdefault("DATABASE_URL", "sqlite://")
