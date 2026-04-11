from src.database import Main_Base
from sqlalchemy.orm import mapped_column,Mapped,
from sqlalchemy import Integer,Boolean,ForeignKey
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.models.main.vehicles import VehiclesORM

class WhitelistORM(Main_Base):

    __tablename__ = 'whitelist'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    vehicle_id: Mapped[int] = mapped_column(
        ForeignKey('vehicle.id',
                   ondelete='CASCADE',
                   onupdate='CASCADE',
                   ),
        unique=True,
        nullable=False
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    whitelisted: Mapped[list['VehiclesORM']] = mapped_column()

