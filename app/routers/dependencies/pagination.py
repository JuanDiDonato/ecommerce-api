from fastapi import HTTPException

from app.schemas.pagination.pageable import Pageable


def get_pagination(page: int = 1, size: int = 10) -> Pageable:
    if page < 1:
        raise HTTPException(status_code=400, detail="Page must be equals or greater than one")
    if size < 1 or size > 100:
        raise HTTPException(status_code=400, detail="Size must be greater or equals than one and less than one hundred")

    skip: int = (page - 1) * size
    return Pageable(skip, page, size)