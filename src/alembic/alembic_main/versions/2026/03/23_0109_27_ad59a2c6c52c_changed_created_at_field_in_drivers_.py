"""changed created_at field in drivers table

Revision ID: ad59a2c6c52c
Revises: 99753ef8a090
Create Date: 2026-03-23 01:09:27.197924

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "ad59a2c6c52c"
down_revision: Union[str, Sequence[str], None] = "99753ef8a090"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # изменить тип
    op.alter_column(
        "drivers",
        "created_at",
        type_=sa.DateTime(timezone=True),
        existing_type=sa.DateTime(),
    )

    # добавить default
    op.alter_column(
        "drivers",
        "created_at",
        server_default=sa.func.now(),
    )

    # сделать NOT NULL
    op.alter_column(
        "drivers",
        "created_at",
        nullable=False,
    )


def downgrade() -> None:
    op.alter_column(
        "drivers",
        "created_at",
        nullable=True,
        server_default=None,
        type_=sa.DateTime(),
        existing_type=sa.DateTime(timezone=True),
    )
