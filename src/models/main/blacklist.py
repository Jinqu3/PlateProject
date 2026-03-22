from src.database import Main_Base
from sqlalchemy.orm import mapped_column,Mapped
from sqlalchemy import Integer,ForeignKey,Boolean

class BlacklistORM(Main_Base):

    __tablename__ = 'blacklist'

    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    vehicle_id: Mapped[int] = mapped_column(
        ForeignKey('vehicle.id',
                   ondelete='CASCADE',
                   onupdate='CASCADE',
                   ),
        unique=True,
        nullable=False
    )
    is_active: Mapped[bool] = mapped_column(Boolean,default=True)

