from datetime import datetime, timezone
from sqlalchemy import String, Integer, Float
from sqlalchemy.orm import Mapped, mapped_column
from src.database import Analytics_Base

class VehicleEventsORM(Analytics_Base):

    __tablename__ = "vehicle_events"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    plate_number: Mapped[str] = mapped_column(
        String(20),
        index=True,
        nullable=True,
        comment="Распознанный номер автомобиля"
    )

    camera_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        comment="Камера, на которой произошло событие"
    )

    confidence: Mapped[float] = mapped_column(
        Float,
        nullable=True,
        comment="Уверенность распознавания номера"
    )

    decision: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        comment="Решение системы: open / deny / unknown"
    )

    image_path: Mapped[str] = mapped_column(
        String(255),
        nullable=True,
        comment="Путь к фото события"
    )

    plate_crop_image_path: Mapped[str] = mapped_column(
        String(255),
        nullable=True,
        comment="Кроп номера"
    )

    video_path: Mapped[str] = mapped_column(
        String(255),
        nullable=True,
        comment="Путь к видео события"
    )

    created_at: Mapped[datetime] = mapped_column(
        default=datetime.now(timezone.utc),
        index=True,
        comment="Время события"
    )