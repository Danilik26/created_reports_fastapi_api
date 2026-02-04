from uuid import UUID, uuid4
from datetime import datetime
from sqlalchemy import String, DateTime, Boolean, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from server_generetad_reports.worck_db.models.base_class import Base


class UserMoedl(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(primary_key = True, default = uuid4)
    username: Mapped[str] = mapped_column(String(30), unique = True, index = True)
    hashed_password: Mapped[str] = mapped_column(String(1000))

    creted_at: Mapped[datetime] = mapped_column(DateTime(), server_default = func.now())
    updates_at: Mapped[datetime] = mapped_column(DateTime(),
                                    server_default = func.now(),
                                    onupdate = func.now() 
                                    )

    is_active: Mapped[bool] = mapped_column(Boolean(), default = True)

    reports: Mapped[list["ReportModel"]] = relationship(back_populates = "user", cascade = "all, delete-orphan")