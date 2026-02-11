from abc import ABC
from abc import abstractmethod

from typing import Type, Generic, TypeVar, Any, Optional

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete

class BaseRepository(ABC):
    
    @abstractmethod
    async def get(self):
        """
        Docstring for get
        
        make you method get for you models
        """
        pass

    @abstractmethod
    async def update(self):
        """
        Docstring for update
        
        make you method update for you models
        """
        pass

    @abstractmethod
    async def delete(self):
        """
        Docstring for delete
        
        make you method for delete for you models
        """
        pass

ModelType = TypeVar("ModelType")


class Repository(BaseRepository, Generic[ModelType]):

    def __init__(self, model: Type[ModelType], session: AsyncSession):
        self.model = model
        self.session = session

    async def get(self, id: Any) -> Optional[ModelType]:
        query = select(self.model).where(self.model.id == id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
    
    async def create(self, value_to_create: dict[str, Any]):
        new_note = self.model(**value_to_create)
        self.session.add(new_note)
        await self.session.flush()
        await self.session.refresh(new_note)
        return new_note
    
    async def update(self, id: Any, value_to_update: dict[str : Any]) -> Optional[ModelType]:
        query = update(self.model).where(self.model.id == id).values(**value_to_update).returning(self.model)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()
    
    async def delete(self, id: Any) -> Optional[ModelType]:
        query = delete(self.model).where(self.model.id == id)
        result = await self.session.execute(query)
        return result.rowcount > 0