from abc import ABC, abstractmethod
from typing import Any


class IUnitOfWorkBase(ABC):

    report_repository: Any
    user_repository: Any

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            await self.rollback()
        else:
            await self.commit()

    @abstractmethod
    async def commit(self):
        pass

    @abstractmethod
    async def rollback(self):
        pass



