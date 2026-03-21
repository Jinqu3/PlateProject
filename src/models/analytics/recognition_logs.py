from datetime import datetime, timezone
from sqlalchemy import String, Integer, Float,ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column
from src.database import Analytics_Base

class RecognitionLogsORM(Analytics_Base):

    __tablename__ = "recognition_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    event_id: Mapped[int] = mapped_column(
        ForeignKey("vehicle_events.id", ondelete="SET NULL"),
        index=True
    )

    detected_plate: Mapped[str] = mapped_column(
        String(20),
        nullable=True,
        comment="Номер, который увидела нейросеть"
    )

    confidence: Mapped[float] = mapped_column(
        Float,
        nullable=True,
        comment="Уверенность модели"
    )

    bbox: Mapped[dict] = mapped_column(
        JSON,
        nullable=True,
        comment="Bounding box номера"
    )


    created_at: Mapped[datetime] = mapped_column(
        default=datetime.now(timezone.utc),
        index=True
    )