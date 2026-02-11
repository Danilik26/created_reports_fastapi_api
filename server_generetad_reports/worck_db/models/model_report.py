from uuid import UUID, uuid4
from typing import Optional
from datetime import datetime
from enum import Enum
from sqlalchemy import String, DateTime, ForeignKey, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from server_generetad_reports.worck_db.models.base_class import Base


class EnumsStatus(Enum):
    status_padding: str = "PEDDING"
    status_processing: str = "PROCESSING"
    status_complited: str = "COMPLITED"
    status_failed: str = "FAILED"


class ReportModel(Base):
    __tablename__ = "reports"

    id: Mapped[UUID] = mapped_column(primary_key = True, default = uuid4)
    
    status: Mapped[EnumsStatus] = mapped_column(
        String(15), 
        default = EnumsStatus.status_padding.value,
        server_default = EnumsStatus.status_padding.value
        )
    
    params: Mapped[Optional[dict]] = mapped_column(JSONB(), nullable = True)

    result_url: Mapped[Optional[str]] = mapped_column(String(10000), nullable = True)

    created_at: Mapped[datetime] = mapped_column(DateTime(), server_default = func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(),
                                                server_default = func.now(),
                                                onupdate = func.now()
                                                )

    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id", ondelete = "CASCADE"), index = True)

    user: Mapped["UserModel"] = relationship(back_populates = "reports")