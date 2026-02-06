from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from server_generetad_reports.worck_db.repository.base_repository import Repository
from server_generetad_reports.worck_db.models.model_user import UserModel


class UserReposiroty(Repository):
    def __init__(self, session: AsyncSession):
        super().__init__(model = UserModel, session = session)

    async def get_user_by_username(self, username: str) -> UserModel:
        query = select(self.model).where(self.model.username == username)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()