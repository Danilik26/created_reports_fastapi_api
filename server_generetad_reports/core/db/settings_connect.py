import os

from sqlalchemy.ext.asyncio import create_async_engine
from server_generetad_reports.core.config_data import DB_URL

ENGEN = create_async_engine(DB_URL, pool_pre_ping = True)