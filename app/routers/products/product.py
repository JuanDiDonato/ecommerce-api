from typing import Annotated, Optional

from fastapi import APIRouter, Depends, UploadFile, File, Security

from app.routers.dependencies.pagination import get_pagination
from app.schemas.pagination.pageable import Pageable, PaginatedResponse
from app.schemas.product.product import Product
from app.schemas.product.query_product_filter import QueryFilter
from app.service.product import ProductService
from app.routers.dependencies.service_injection import get_product_service
from app.routers.dependencies.json_parser import json_form_to_product
from app.utils.token_validation import VerifyToken

# Router config
router: APIRouter = APIRouter(tags=["products"])
ServiceDep = Annotated[ProductService, Depends(get_product_service)]
auth: VerifyToken = VerifyToken()

@router.post("/filter", response_model=PaginatedResponse[Product], response_model_exclude_none=True)
async def get_by_filter(service: ServiceDep,
                        auth_result: str = Security(auth.verify),
                        query_filter: Optional[QueryFilter] = None,
                        pageable: Pageable = Depends(get_pagination)):
    return await service.filter(query_filter, pageable)


@router.post("/", status_code=204)
async def create(service: ServiceDep,
                 product: Annotated[Product, Depends(json_form_to_product)],
                 auth_result: str = Security(auth.verify),
                 file: Annotated[UploadFile | None, File()] = None):
    await service.create(product, file)


@router.get("/{product_id}", response_model=Product, status_code=200)
async def get_by_id(service: ServiceDep, product_id: int, auth_result: str = Security(auth.verify)):
    return await service.get_by_id(product_id)


@router.put("/{product_id}", response_model=Product, status_code=200)
async def update_by_id(service: ServiceDep,
                       product: Annotated[Product, Depends(json_form_to_product)], product_id: int,
                       file: Annotated[UploadFile | None, File()] = None,
                       auth_result: str = Security(auth.verify)):
    return await service.update(product_id, product, file)


@router.delete("/{product_id}", status_code=204)
async def delete_by_id(service: ServiceDep, product_id: int, auth_result: str = Security(auth.verify)):
    await service.delete(product_id)
