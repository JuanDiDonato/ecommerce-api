import math
from typing import Sequence, Optional

from fastapi import UploadFile
from fastapi.exceptions import HTTPException
from sqlalchemy import BinaryExpression

from app.models.product import ProductEntity
from app.repository.product import ProductRepository
from app.schemas.pagination.pageable import Pageable, PaginatedResponse
from app.schemas.product.product import Product
from app.schemas.product.query_product_filter import QueryFilter
from app.service.files import FilesService
from app.utils.filter import ProductFilterUtils


class ProductService:

    def __init__(self, product_repository: ProductRepository, files_service: FilesService):
        self.product_repository: ProductRepository = product_repository
        self.files_service: FilesService = files_service


    async def filter(self, query_filter: Optional[QueryFilter], pageable: Pageable) -> PaginatedResponse[Product]:
        if query_filter:
            filter_expression: BinaryExpression[ProductEntity] = ProductFilterUtils.translate_condition(query_filter.filter, ProductEntity.__table__)
            products, total = await self.product_repository.find_by_filter(filter_expression, pageable.skip, pageable.limit)
        else:
            products, total = await self.product_repository.find_all(pageable.skip, pageable.limit)
        total_pages: int = math.ceil(total / pageable.size)
        data: list[Product] = [p.to_schema() for p in products]
        return PaginatedResponse.builder().set_size(len(data)).set_page(pageable.page).set_data(data).set_total_pages(total_pages).build()

    async def get_all(self, pageable: Pageable) -> PaginatedResponse[Product]:
        products: tuple[Sequence[ProductEntity], int] = await self.product_repository.find_all(pageable.skip, pageable.limit)
        data: list[Product] = [p.to_schema() for p in products[0]]
        total_pages: int = math.ceil(products[1] / pageable.size)
        return PaginatedResponse.builder().set_size(len(data)).set_page(pageable.page).set_data(data).set_total_pages(total_pages).build()

    async def get_by_id(self, product_id: int) -> Optional[Product]:
        product_entity: ProductEntity = await self._get_product_by_id(product_id)
        return product_entity.to_schema_with_reviews()

    async def create(self, product: Product, image: Optional[UploadFile]) -> None:
        product_entity: ProductEntity = ProductEntity.from_schema(product)
        if image:
            image_link: str = await self.files_service.write(image)
            product_entity.image_link = image_link

        await self.product_repository.save(product_entity)

    async def update(self, product_id: int, product: Product, image: Optional[UploadFile]) -> Product:
        product_entity: ProductEntity = await self._get_product_by_id(product_id)
        if image:
            old_image_name: str = product_entity.image_link.split("/")[-1]
            self.files_service.delete(old_image_name)

            image_link: str = await self.files_service.write(image)
            product_entity.image_link = image_link
        else:
            product_entity.image_link = product.image_link

        product_entity.description = product.description
        product_entity.title = product.title
        product_entity.price = product.price
        product_entity.sale_price = product.sale_price
        product_entity.brand = product.brand
        product_entity.availability = product.availability
        product_entity.installments_price = product.installments_price
        product_entity.installments = product.installments
        product_entity.stock = product.stock
        product_entity.custom_fields = product.custom_fields

        saved_product: ProductEntity = await self.product_repository.save(product_entity)
        return saved_product.to_schema_with_reviews()

    async def delete(self, product_id: int) -> None:
        product_entity: ProductEntity = await self._get_product_by_id(product_id)
        old_image_name: str = product_entity.image_link.split("/")[-1]
        self.files_service.delete(old_image_name)

        await self.product_repository.delete(product_entity)

    async def _get_product_by_id(self, product_id: int) -> ProductEntity:
        product_entity: Optional[ProductEntity] = await self.product_repository.find_by_id(product_id)
        if not product_entity:
            raise HTTPException(status_code=400, detail="Unknow product id")
        return product_entity
