from abc import ABC, abstractmethod

from typing import Sequence, Optional, TypeVar, Generic
from sqlalchemy.ext.asyncio import AsyncSession

# Define un TypeVar para los modelos de entidad
T = TypeVar('T')


class Repository(ABC, Generic[T]):
    def __init__(self, session: AsyncSession):
        self.session = session

    @abstractmethod
    async def find_all(self, offset: int, limit: int) -> tuple[Sequence[T], int]:
        raise NotImplementedError

    @abstractmethod
    async def find_by_id(self, entity_id: int) -> Optional[T]:
        raise NotImplementedError

    @abstractmethod
    async def save(self, entity: T) -> T:
        raise NotImplementedError

    @abstractmethod
    async def delete(self, entity: T) -> None:
        raise NotImplementedError
