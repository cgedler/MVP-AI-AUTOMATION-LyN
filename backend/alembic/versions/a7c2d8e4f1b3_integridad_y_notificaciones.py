"""
@brief Define una revisión de esquema gestionada por Alembic.
@author Christopher Gedler
@version 1.0
"""

from typing import Sequence, Union

from alembic import op

revision: str = "a7c2d8e4f1b3"
down_revision: Union[str, Sequence[str], None] = "5f9da1d6acb6"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """
    @brief Aplica los cambios definidos por esta revisión de Alembic.
    @return Resultado de tipo None.
    @author Christopher Gedler
    @version 1.0
    """
    op.create_unique_constraint(
        "uq_notificacion_contenido",
        "notificaciones",
        ["id_oportunidad", "canal", "destinatario", "estado"],
    )


def downgrade() -> None:
    """
    @brief Revierte los cambios definidos por esta revisión de Alembic.
    @return Resultado de tipo None.
    @author Christopher Gedler
    @version 1.0
    """
    op.drop_constraint(
        "uq_notificacion_contenido",
        "notificaciones",
        type_="unique",
    )
