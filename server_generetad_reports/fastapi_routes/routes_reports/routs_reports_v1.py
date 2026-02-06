from fastapi import APIRouter, Depends, status, HTTPException
from uuid import UUID

from server_generetad_reports.pydantic_shemas.shemas_for_reports import ReportCreateSchema, ReportResponseSchema
from server_generetad_reports.worck_db.models.model_user import UserModel
from server_generetad_reports.core import get_current_user
from server_generetad_reports.services.service_report import ReportService

router = APIRouter(prefix = "/api/v1/reports", tags = ["Reports"])

@router.post("/", response_model = ReportResponseSchema, status_code = status.HTTP_201_CREATED)
async def create_report(
    payload: ReportCreateSchema,
    user: UserModel = Depends(get_current_user),
    service: ReportService = Depends()
):
    return await service.create_new_report(user_id = user.id, data = payload)

@router.get("/{report_id}", response_model = ReportResponseSchema)
async def get_response_status(
    report_id: UUID,
    user_id: UserModel = Depends(get_current_user),
    service: ReportService = Depends()
):
    report = await service.get_report_by_id(report_id)
    if not report or report.user_id != user_id:
        raise HTTPException(status_code = 404, detail = "Report not found")
    return report

@router.get("/", response_model = list[ReportResponseSchema])
async def get_list_user_reports(
    user_id: UserModel = Depends(get_current_user),
    service: ReportService = Depends()
):
    return await service.get_reports_by_user(user_id = user_id)