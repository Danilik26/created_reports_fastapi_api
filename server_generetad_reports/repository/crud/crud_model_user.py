from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete

from server_generetad_reports.models.model_user import UserMoedl

class UserCRUD:

    def __init__(self, session):
        self.session: AsyncSession = session