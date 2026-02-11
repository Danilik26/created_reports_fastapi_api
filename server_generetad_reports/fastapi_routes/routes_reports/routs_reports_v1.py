from fastapi import APIRouter, Depends, status, HTTPException
from uuid import UUID

from server_generetad_reports.pydantic_shemas.shemas_for_reports.schemas_reports import ReportCreateSchema, ReportResponseSchema
from server_generetad_reports.worck_db.models.model_user import UserModel
from server_generetad_reports.core.security import get_current_user
from server_generetad_reports.services.reports.reports_logic_v1 import ReportService
from server_generetad_reports.worck_db.unit_of_work.unit_of_work_db import DBUnitOfWorck
from server_generetad_reports.utils.pdf_generator import PDFGenerator

router = APIRouter(prefix = "/api/v1/reports", tags = ["Reports"])

def get_report_service():
    uow = DBUnitOfWorck()
    pdf_gen = PDFGenerator()
    return ReportService(uow, pdf_gen)

@router.post("/", response_model = ReportResponseSchema, status_code = status.HTTP_201_CREATED)
async def create_report(
    payload: ReportCreateSchema,
    user: UserModel = Depends(get_current_user),
    service: ReportService = Depends(get_report_service)
):
    return await service.create_new_report(user_id = user.id, report_data = payload)

@router.get("/{report_id}", response_model = ReportResponseSchema)
async def get_response_status(
    report_id: UUID,
    current_user: UserModel = Depends(get_current_user),
    service: ReportService = Depends(get_report_service)
):
    report = await service.get_report_by_id(report_id)
    if not report or report.user_id != current_user:
        raise HTTPException(status_code = 404, detail = "Report not found")
    return report

@router.get("/", response_model = list[ReportResponseSchema])
async def get_list_user_reports(
    user_id: UserModel = Depends(get_current_user),
    service: ReportService = Depends(get_report_service)
):
    return await service.get_all_reports_user(user_id = user_id)