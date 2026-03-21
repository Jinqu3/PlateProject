from src.database import Main_Base
from sqlalchemy.orm import mapped_column,Mapped
from sqlalchemy import String,Integer,ForeignKey

class VehiclesORM(Main_Base):

    __tablename__ = 'vehicle'

    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    driver: Mapped[int] = mapped_column(
        ForeignKey('drivers.id',
                   ondelete='CASCADE',
                   onupdate='CASCADE',
                   ),
        unique=True,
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
