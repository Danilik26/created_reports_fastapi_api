from celery import Celery

from server_generetad_reports.core.config_data import settings



celery_app = Celery(
    "report_tasks",
    broker=settings.redis_url,
    backend=settings.redis_url
)

celery_app.autodiscover_tasks(["server_generetad_reports.tasks"])

celery_app.conf.update(
    task_serializer = "json",
    accept_content = ["json"],
    result_serializer = "json",
    timezone = "UTC",
    enable_utc = True
)