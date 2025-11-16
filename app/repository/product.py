from typing import Sequence, Optional, Any, Coroutine

from sqlalchemy import select, Result, Select, BinaryExpression, func
from sqlalchemy.orm import selectinload

from app.interface.repository import Repository
from app.models.product import ProductEntity


class ProductRepository(Repository):

    async def find_all(self, offset: int, limit: int) -> tuple[Sequence[ProductEntity], int]:
        # TODO: Hacer que devuelva una clase con atributos en vez de una tupla
        total_items: int = await self.count()
        result: Result[tuple[ProductEntity]] = await self.session.execute(select(ProductEntity)
                                                                          .offset(offset)
                                                                          .limit(limit))
        return result.scalars().all(), total_items

    async def find_by_id(self, product_id: int) -> Optional[ProductEntity]:
        result: Result[tuple[ProductEntity]] = await self.session.execute(select(ProductEntity)
                                                                          .options(selectinload(ProductEntity.reviews))
                                                                          .where(ProductEntity.id == product_id))
        return result.scalars().first()

    async def save(self, product: ProductEntity) -> ProductEntity:
        self.session.add(product)
        await self.session.commit()
        await self.session.refresh(product)
        return product

    async def delete(self, product: ProductEntity) -> None:
        await self.session.delete(product)
        await self.session.commit()

    async def find_by_filter(self, product_filter: BinaryExpression[ProductEntity], offset: int, limit: int) -> tuple[Sequence[ProductEntity], int]:
        total_items: int = await self.count()
        stmt: Select[Any] = select(ProductEntity).where(product_filter).offset(offset).limit(limit)
        result: Result[tuple[ProductEntity]] = await self.session.execute(stmt)
        return result.scalars().all(), total_items

    async def count(self) -> int:
        count_statement: Select[ProductEntity] = select(func.count()).select_from(ProductEntity)
        total_result = await self.session.execute(count_statement)
        return total_result.scalar_one()
