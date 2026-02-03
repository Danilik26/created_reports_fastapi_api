from datetime import datetime
from enum import Enum
from sqlalchemy import String, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from server_generetad_reports.worck_db.models.base_class import Base


class EnumsStatus(Enum):
    status_padding: str = "PEDDING"
    status_processing: str = "PROCESSING"
    status_complited: str = "COMPLITED"
    status_failed: str = "FAILED"




class ReportModel(Base):
    __tablename__ = "reports"

    id: Mapped[int] = mapped_column(primary_key = True)
    
    status: Mapped[EnumsStatus] = mapped_column(String(15), default = EnumsStatus.status_padding)
    
    params: Mapped[dict] = mapped_column(JSONB())

    result_url: Mapped[str] = mapped_column(String(10000), nullable = True)

    created_at: Mapped[datetime] = mapped_column(DateTime(), default = datetime.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime())

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))