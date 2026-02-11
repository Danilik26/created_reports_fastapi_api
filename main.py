import asyncio
import json
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from server_generetad_reports.core.redis_client import redis_client
from server_generetad_reports.core.websoket_manager import manager 
from server_generetad_reports.core.config_data import settings
from server_generetad_reports.core.exceptions import BaseAppException


from server_generetad_reports.fastapi_routes.routes_auth.routs_auth_v1 import router as rout_auth
from server_generetad_reports.fastapi_routes.routes_reports.routs_reports_v1 import router as rout_report
from server_generetad_reports.fastapi_routes.ws_routes.ws_v1 import router as rout_ws


logging.basicConfig(level = logging.INFO)
logger = logging.getLogger(__name__)

async def redis_listener():
    try:
        redis = await redis_client.get_client()
        pubsub = redis.pubsub()
        await pubsub.subscribe("report_notifications")

        logger.info("Redis Pub/Sub listener started on channel 'report_notifications'")

        async for message in pubsub.listen():
            if message["type"] == "message":
                data = json.loads(message["data"])
                user_id = data.get("user_id")
                if user_id:
                    await manager.send_personal_message(str(user_id), data)
                    logger.info(f"Notification sent to user {user_id}")

    except asyncio.CancelledError:
        logger.info("Redis listener task cancelled")
    
    except Exception as e:
        logger.info(f"Error in redis_listener: {e}")

@asynccontextmanager
async def lifespan(app: FastAPI):
    await redis_client.connect()

    listener_task = asyncio.create_task(redis_listener())
    logger.info("Application startup complete")
    yield

    listener_task.cancel()
    try:
        await listener_task
    except asyncio.CancelledError:
        pass

    await redis_client.close()
    logger.info("Application shutdown complete")


app = FastAPI(
    title = "Generated Reports API",
    version = "1.0.0",
    lifespan = lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(rout_auth)
app.include_router(rout_report)
app.include_router(rout_ws)

@app.exception_handler(BaseAppException)
async def app_exception_handler(request: Request, exc: BaseAppException):
    return JSONResponse(
        status_code = exc.status_code,
        content = {
            "error": exc.__class__.__name__,
            "message": exc.message,
            "details": exc.details
        }
    )

@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Server is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="localhost", port=8000, reload=True)