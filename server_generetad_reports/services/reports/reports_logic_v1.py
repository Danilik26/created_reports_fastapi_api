from uuid import UUID

from server_generetad_reports.worck_db import IUnitOfWorkBase
from server_generetad_reports.pydantic_shemas.shemas_for_reports import ReportCreateSchema, ReportResponseSchema
from server_generetad_reports.worck_db.models.model_user import UserModel
from server_generetad_reports.worck_db.models.model_report import ReportModel


class ReportService:
    def __init__(self, uow: IUnitOfWorkBase):
        self.uow = uow

    async def create_new_report(self, user_id: UUID, report_data: ReportCreateSchema) -> ReportModel:
        async with self.uow:
            report_dict = report_data.model_dump()
            report_dict["user_id"] = user_id
            report: UserModel = await self.uow.report_repository.create(report_dict)
            return report
        
    async def get_all_reports_user(self, user_id: UUID) -> list[ReportResponseSchema]:
        async with self.uow:
            return await self.uow.report_repository.get_all_for_user_id(user_id)
        
    async def get_report_by_id(self, user_id: UUID, report_id: UUID) -> ReportResponseSchema:
        async with self.uow:
            return await self.uow.report_repository.get_report_by_id(user_id, report_id)