from uuid import UUID

from server_generetad_reports.worck_db.unit_of_work.unit_of_work_db import IUnitOfWorkBase
from server_generetad_reports.pydantic_shemas.shemas_for_reports.schemas_reports import ReportCreateSchema, ReportResponseSchema
from server_generetad_reports.worck_db.models.model_report import ReportModel
from server_generetad_reports.worck_db.models.model_report import EnumsStatus
from server_generetad_reports.utils.pdf_generator import PDFGenerator



class ReportService:
    def __init__(self, uow: IUnitOfWorkBase, pdf_gen: PDFGenerator):
        self.uow = uow
        self.pdf_gen = pdf_gen

    async def create_new_report(self, user_id: UUID, report_data: ReportCreateSchema) -> ReportModel:
        async with self.uow:
            report_dict = report_data.model_dump()
            report_dict["user_id"] = user_id
            report: ReportModel = await self.uow.report_repository.create(report_dict)
            from server_generetad_reports.tasks_celery.reports import genetare_report_task
            genetare_report_task.delay(str(report.id), str(user_id), report_dict)
            return report
        
    async def get_all_reports_user(self, user_id: UUID) -> list[ReportResponseSchema]:
        async with self.uow:
            return await self.uow.report_repository.get_all_for_user_id(user_id)
        
    async def get_report_by_id(self, user_id: UUID, report_id: UUID) -> ReportResponseSchema | None:
        async with self.uow:
            return await self.uow.report_repository.get_report_by_id(user_id, report_id)
        
    async def run_generate_logic(self, report_id: UUID, data: dict):
        try:
            file_path = await self.pdf_gen.generate(report_id, data)
            async with self.uow:
                update_report_obj = await self.uow.report_repository.update(report_id, {
                    "status": EnumsStatus.status_complited.value,
                    "result_url":file_path
                })
            final_data = ReportResponseSchema.model_validate(update_report_obj)
            return final_data.result_url
        except Exception as e:
            async with self.uow:
                await self.uow.report_repository.update(report_id, {"status": EnumsStatus.status_failed.value})
            raise e