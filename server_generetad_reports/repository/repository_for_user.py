from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from server_generetad_reports.repository.base_repository import Repository
from server_generetad_reports.models.model_user import UserMoedl


class UserReposiroty(Repository):
    def __init__(self, session: AsyncSession):
        super().__init__(model = UserMoedl, session = session)

    async def get_user_by_username(self, username: str) -> UserMoedl:
        query = select(self.model).where(self.model.username == username)
        result = await self.session.execute(query)
        return result.all()