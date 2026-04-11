from src.database import Main_Base
from sqlalchemy.orm import mapped_column,Mapped,relationship
from sqlalchemy import String,Integer,ForeignKey
from typing import TYPE_CHECKING,Optional

if TYPE_CHECKING:
    from src.models.main.whitelist import WhitelistORM

class VehiclesORM(Main_Base):

    __tablename__ = 'vehicle'

    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    driver_id: Mapped[int] = mapped_column(Integer,
        ForeignKey('drivers.id',
                   ondelete='CASCADE',
                   onupdate='CASCADE',
                   ),
        nullable=False
    )
    plate_number: Mapped[str] = mapped_column(
        String(20),
        unique=True,
        nullable=False,
        comment="Номер автомобиля + регион"
    )
    brand: Mapped[str] = mapped_column(String(50), nullable=True)
    model: Mapped[str] = mapped_column(String(50), nullable=True)
    color: Mapped[str] = mapped_column(String(50), nullable=True)
    whitelisted: Mapped[Optional["WhitelistORM"]]  = relationship(back_populates='vehicle')
