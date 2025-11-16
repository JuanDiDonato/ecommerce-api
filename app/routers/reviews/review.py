from typing import Annotated

from fastapi import APIRouter, Depends, Security

from app.routers.dependencies.service_injection import get_review_service
from app.schemas.review.review import Review
from app.service.review import ReviewService
from app.utils.token_validation import VerifyToken

# Router config
router: APIRouter = APIRouter(tags=["reviews"])
ServiceDep = Annotated[ReviewService, Depends(get_review_service)]
auth: VerifyToken = VerifyToken()

@router.post("/", response_model=Review)
async def create(service: ServiceDep, review: Review, auth_result: str = Security(auth.verify)):
    return await service.create(review)

@router.get("/{review_id}", response_model=Review)
async def get_by_id(service: ServiceDep, review_id: int, auth_result: str = Security(auth.verify)):
    return await service.get_by_id(review_id)

@router.put("/{review_id}", response_model=Review)
async def update_by_id(service: ServiceDep, review_id: int, review: Review, auth_result: str = Security(auth.verify)):
    return await service.update(review_id, review)

@router.delete("/{review_id}", status_code=204)
async def delete_by_id(service: ServiceDep, review_id: int, auth_result: str = Security(auth.verify)):
    await service.delete(review_id)
