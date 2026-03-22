"""changed field from driver to driver id and vehicle to vehicle_id

Revision ID: a8e93bd53d95
Revises: 5baff6c21944
Create Date: 2026-03-22 19:13:47.420993

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "a8e93bd53d95"
down_revision: Union[str, Sequence[str], None] = "5baff6c21944"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    # blacklist.vehicle -> blacklist.vehicle_id
    op.alter_column(
        "blacklist",
        "vehicle",
        new_column_name="vehicle_id"
    )

    # vehicle.driver -> vehicle.driver_id
    op.alter_column(
        "vehicle",
        "driver",
        new_column_name="driver_id"
    )

    # whitelist.vehicle -> whitelist.vehicle_id
    op.alter_column(
        "whitelist",
        "vehicle",
        new_column_name="vehicle_id"
    )

def downgrade() -> None:

    op.alter_column(
        "blacklist",
        "vehicle_id",
        new_column_name="vehicle"
    )

    op.alter_column(
        "vehicle",
        "driver_id",
        new_column_name="driver"
    )

    op.alter_column(
        "whitelist",
        "vehicle_id",
        new_column_name="vehicle"
    )