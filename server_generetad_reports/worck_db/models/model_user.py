from datetime import datetime
from sqlalchemy import String, DateTime, Boolean
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from server_generetad_reports.worck_db.models.base_class import Base


class UserMoedl(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key = True)
    username: Mapped[str] = mapped_column(String(30), unique = True)
    password: Mapped[str] = mapped_column(String(1000))

    creted_at: Mapped[datetime] = mapped_column(DateTime(), default = datetime.now())
    updates_at: Mapped[datetime] = mapped_column(DateTime(), nullable = True)

    is_active: Mapped[bool] = mapped_column(Boolean(), default = True)