import time
import asyncio

from uuid import UUID
from server_generetad_reports.core import celery_app
from server_generetad_reports.worck_db import DBUnitOfWorck
from server_generetad_reports.services.reports import ReportService
from server_generetad_reports.utils.pdf_generator import PDFGenerator


@celery_app.task(name = "generate_report_task")
def genetare_report_task(report_id: UUID, data: dict):
    print(f"Started generate report for id {report_id}")
    time.sleep(10)
    loop = asyncio.get_event_loop()

    print(f"Report {report_id} finished!")
    return loop.run_until_complete(_run_async_report_logic(str(report_id), data))

async def _run_async_report_logic(report_id: str, data: dict):
    uow = DBUnitOfWorck()
    pdf_gen = PDFGenerator()
    service = ReportService(uow, pdf_gen)

    try:
        file_path = await service.run_generate_logic(report_id, data)
        return {"status":"success", "file_path": file_path}
    except Exception as e:
        print(f"[Celery Worker Error]: {e}]")
        return {"status": "error", "message": str(e)}