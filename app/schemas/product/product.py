from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional

from app.schemas.review.review import Review


@dataclass
class Product:
    title: str
    description: str
    price: str
    sale_price: str
    image_link: str
    brand: str
    availability: str
    stock: int
    installments: int
    installments_price: str
    custom_fields: str
    category: str
    id: Optional[int] = None
    reviews: Optional[list[Review]] = field(default_factory=list)


    @classmethod
    def builder(cls):
        return ProductBuilder()


class ProductBuilder:

    def __init__(self):
        self.id: Optional[int] = None
        self.title: str = ""
        self.description: str = ""
        self.price: str = ""
        self.sale_price: str = ""
        self.image_link: str = ""
        self.brand: str = ""
        self.availability: str = "out_of_stock"
        self.stock: int = 0
        self.installments: int = 1
        self.installments_price: str = ""
        self.custom_fields: str = ""
        self.category: str = ""
        self.reviews: Optional[list[Review]] = None

    def set_id(self, value: int) -> ProductBuilder:
        self.id = value
        return self

    def set_title(self, value: str) -> ProductBuilder:
        self.title = value
        return self

    def set_description(self, value: str) -> ProductBuilder:
        self.description = value
        return self

    def set_price(self, value: str) -> ProductBuilder:
        self.price = value
        return self

    def set_sale_price(self, value: str) -> ProductBuilder:
        self.sale_price = value
        return self

    def set_image_link(self, value: str) -> ProductBuilder:
        self.image_link = value
        return self

    def set_brand(self, value: str) -> ProductBuilder:
        self.brand = value
        return self

    def set_availability(self, value: str) -> ProductBuilder:
        self.availability = value
        return self

    def set_stock(self, value: int) -> ProductBuilder:
        self.stock = value
        return self

    def set_installments(self, value: int) -> ProductBuilder:
        self.installments = value
        return self

    def set_installments_price(self, value: str) -> ProductBuilder:
        self.installments_price = value
        return self

    def set_custom_fields(self, value: str) -> ProductBuilder:
        self.custom_fields = value
        return self

    def set_category(self, value: str) -> ProductBuilder:
        self.category = value
        return self

    def set_reviews(self, value: list[Review]) -> ProductBuilder:
        self.reviews = value
        return self

    def build(self) -> Product:
        return Product(
            self.title,
            self.description,
            self.price,
            self.sale_price,
            self.image_link,
            self.brand,
            self.availability,
            self.stock,
            self.installments,
            self.installments_price,
            self.custom_fields,
            self.category,
            self.id,
            self.reviews
        )
