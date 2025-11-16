from typing import Sequence, Optional

from sqlalchemy import select

from app.interface.repository import Repository
from app.models.review import ReviewEntity


class ReviewRepository(Repository):

    async def find_all(self, offset: int, limit: int) -> Sequence[ReviewEntity]:
        result = await self.session.execute(select(ReviewEntity).offset(offset).limit(limit))
        return result.scalars().all()

    async def find_by_id(self, product_id: int) -> Optional[ReviewEntity]:
        return await self.session.get(ReviewEntity, product_id)

    async def save(self, product: ReviewEntity) -> ReviewEntity:
        self.session.add(product)
        await self.session.commit()
        await self.session.refresh(product)
        return product

    async def delete(self, product: ReviewEntity) -> None:
        await self.session.delete(product)
        await self.session.commit()
