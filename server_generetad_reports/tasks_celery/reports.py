import asyncio
import redis
import json

from uuid import UUID
from server_generetad_reports.core.celery_app import celery_app
from server_generetad_reports.core.config_data import settings
from server_generetad_reports.worck_db.unit_of_work.unit_of_work_db import DBUnitOfWorck
from server_generetad_reports.services.reports.reports_logic_v1 import ReportService
from server_generetad_reports.utils.pdf_generator import PDFGenerator


sync_redis = redis.from_url(settings.redis_url, decode_responses=True)

@celery_app.task(name = "genetare_report_task")
def genetare_report_task(report_id: UUID, user_id: str,  data: dict):
    print(f"Started generate report for id {report_id}")
    loop = asyncio.get_event_loop()

    print(f"Report {report_id} finished!")
    return loop.run_until_complete(_run_async_report_logic(str(report_id), user_id, data))

async def _run_async_report_logic(report_id: str, user_id: str, data: dict):
    uow = DBUnitOfWorck()
    pdf_gen = PDFGenerator()
    service = ReportService(uow, pdf_gen)
    report_id_uuid = UUID(report_id)

    try:
        # await asyncio.sleep(10)
        file_path = await service.run_generate_logic(report_id_uuid, data)
        notification_data = {
            "type": "REPORT_READY",
            "user_id": user_id,
            "report_id": report_id,
            "status": "completed",
            "result_url": file_path
        }
        sync_redis.publish("report_notifications", json.dumps(notification_data))
        return {"status":"success", "file_path": file_path}
    except Exception as e:
        error_notification = {
            "type": "REPORT_ERROR",
            "user_id": user_id,
            "report_id": report_id,
            "status": "error",
            "message": str(e)
        }
        sync_redis.publish("report_notifications", json.dumps(error_notification))
        print(f"[Celery Worker Error]: {e}]")
        return {"status": "error", "message": str(e)}