from typing import Optional

from fastapi.exceptions import HTTPException

from app.models.review import ReviewEntity
from app.repository.review import ReviewRepository
from app.schemas.review.review import Review


class ReviewService:

    def __init__(self, repository: ReviewRepository):
        self.repository = repository

    async def get_by_id(self, review_id: int) -> Review:
        review_entity: ReviewEntity = await self._get_entity_by_id(review_id)
        return review_entity.to_schema()

    async def create(self, review: Review) -> Review:
        review_entity: ReviewEntity = ReviewEntity.from_schema(review)
        saved_entity: ReviewEntity = await self.repository.save(review_entity)
        return saved_entity.to_schema()

    async def update(self, review_id: int, review: Review) -> Review:
        review_entity: ReviewEntity = await self._get_entity_by_id(review_id)

        review_entity.description = review.description
        review_entity.score = review.score
        review_entity.likes = review.likes

        saved_entity: ReviewEntity = await self.repository.save(review_entity)
        return saved_entity.to_schema()

    async def delete(self, review_id: int) -> None:
        product_entity: ReviewEntity = await self._get_entity_by_id(review_id)
        await self.repository.delete(product_entity)

    async def _get_entity_by_id(self, review_id: int) -> ReviewEntity:
        review_entity: Optional[ReviewEntity] = await self.repository.find_by_id(review_id)
        if not review_entity:
            raise HTTPException(status_code=400, detail="Unknow review id")
        return review_entity
