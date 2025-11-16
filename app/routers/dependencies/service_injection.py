from typing import Callable, Type, TypeVar

from fastapi import Depends
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database import get_session
from app.interface.repository import Repository
from app.repository.product import ProductRepository
from app.repository.review import ReviewRepository
from app.service.files import FilesService
from app.service.product import ProductService
from app.service.review import ReviewService

T = TypeVar("T", bound=Repository)


def get_repository(repository: Type[T]) -> Callable[[AsyncSession], T]:
    def _get_repository(session: AsyncSession = Depends(get_session)) -> T:
        return repository(session)

    return _get_repository


def get_product_service(repository: ProductRepository = Depends(get_repository(ProductRepository)),
                        files_service: FilesService = Depends()) -> ProductService:
    return ProductService(repository, files_service)


def get_review_service(repository: ReviewRepository = Depends(get_repository(ReviewRepository))) -> ReviewService:
    return ReviewService(repository)
