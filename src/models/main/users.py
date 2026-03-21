from src.database import Main_Base
from sqlalchemy.orm import mapped_column,Mapped
from sqlalchemy import String,Integer,Boolean

class UsersORM(Main_Base):

    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer,primary_key=True)
    email: Mapped[str] = mapped_column(
        String(50),
        nullable=True,
        unique=True,
        comment='email'
    )
    hashed_password: Mapped[str] = mapped_column(String(200))
    is_active: Mapped[bool] = mapped_column(Boolean,default=True)
