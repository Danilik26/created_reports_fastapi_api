import pytest
from server_generetad_reports.worck_db.unit_of_work.unit_of_work_db import DBUnitOfWorck
from server_generetad_reports.tests.conftest import overied_get_session
from server_generetad_reports.worck_db.repository.repository_for_user import UserReposiroty

@pytest.mark.asyncio
async def test_user_repository_create_and_get():
    uow = DBUnitOfWorck(session_gen = overied_get_session)
    async with uow:
        new_user = await uow.user_repository.create({
            "username":"oleg",
            "hashed_password": "fake_hash"
        })
        await uow.commit()
        user_from_db = await uow.user_repository.get_user_by_username("oleg")
        assert user_from_db is not None
        assert user_from_db.id == new_user.id