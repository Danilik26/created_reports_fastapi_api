from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from server_generetad_reports.worck_db.repository.base_repository import Repository
from server_generetad_reports.worck_db.models.model_report import ReportModel


class ReportRepository(Repository):
    
    def __init__(self, session: AsyncSession):
        super().__init__(model = ReportModel, session = session)

    async def get_all_for_user_id(self, user_id: UUID) -> tuple[ReportModel]:
        query = select(self.model).where(self.model.user_id == user_id)
        result = await self.session.execute(query)
        return result.scalars().all()
    
    async def get_report_by_id(self, user_id: UUID, report_id: UUID):
        query = select(self.model).where(self.model.user_id == user_id).where(self.model.report_id == report_id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()