from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from server_generetad_reports.core.db.settings_connect import ENGEN

async_sesion_factory = async_sessionmaker(
    bind = ENGEN,
    class_ = AsyncSession,
    expire_on_commit=False,
)

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_sesion_factory() as session:
        try:
            yield session
        except Exception as e:
            await session.rollback()
            print(f"Exeption: {e}")
        finally:
            await session.aclose()