from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession

from server_generetad_reports.core import get_session

from server_generetad_reports.worck_db.repository.repository_for_report import ReportRepository
from server_generetad_reports.worck_db.repository.repository_for_user import UserReposiroty

from server_generetad_reports.worck_db.unit_of_work.unit_of_work_db_base import IUnitOfWorkBase


class DBUnitOfWorck(IUnitOfWorkBase):

    def __init__(self, session_gen: AsyncGenerator = get_session()):
        self.session_gen = session_gen
        self.session: AsyncSession | None = None

    async def __aenter__(self):
        if not self.session:
            await self.__create_session()
            await self.__register_repository()

        return await super().__aenter__()
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        try:
            await super().__aexit__(exc_type, exc_val, exc_tb)
        finally:
            try:
                await anext(self.session_gen)
            except StopAsyncIteration:
                pass
    
    async def __register_repository(self):
        self.report_repository: ReportRepository = ReportRepository(self.session)
        self.user_repository: UserReposiroty = UserReposiroty(self.session)
    
    async def __create_session(self):
        self.session = await anext(self.session_gen)

    async def commit(self):
        if self.session:
            await self.session.commit()

    async def rollback(self):
        if self.session:
            await self.session.rollback()