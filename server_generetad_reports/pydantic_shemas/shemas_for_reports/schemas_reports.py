from uuid import UUID
from pydantic import BaseModel, ConfigDict
from typing import Optional, Any
from datetime import datetime

from server_generetad_reports.worck_db.models.model_report import EnumsStatus

class ReportCreateSchema(BaseModel):
    filtres: Optional[dict[str, Any]] = None


class ReportResponseSchema(BaseModel):
    id: UUID
    user_id: UUID
    status: EnumsStatus
    params: Optional[dict[str, Any]]
    result_url: Optional[str]
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)