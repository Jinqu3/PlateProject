from src.database import Main_Base
from sqlalchemy.orm import mapped_column,Mapped
from sqlalchemy import String,Integer,DateTime,func
from datetime import datetime

class DriversORM(Main_Base):

    __tablename__ = 'drivers'

    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    first_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment='Имя'
    )
    last_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment='Фамилия'
    )
    patronymic: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment='Отчество'
    )
    first_phone_number: Mapped[str] = mapped_column(
        String(12),
        nullable=True,
        unique=True,
        comment='Номер телефона'
    )
    second_phone_number: Mapped[str] = mapped_column(
        String(12),
        nullable=True,
        unique=True,
        comment='Номер телефона'
    )
    email: Mapped[str] = mapped_column(
        String(50),
        nullable=True,
        unique=True,
        comment='email'
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
        comment="Время создания. timezone = UTC"
    )

