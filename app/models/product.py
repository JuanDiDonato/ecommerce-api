from __future__ import annotations
from typing import List

from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import Mapped, relationship

from app.models.review import ReviewEntity
from app.config.database import Base
from app.schemas.product.product import Product


class ProductEntity(Base):
    __tablename__ = "product"

    id: Mapped[int] = Column(Integer, primary_key=True)
    title: Mapped[str] = Column(String, nullable=False)
    description: Mapped[str] = Column(String, nullable=False)
    price: Mapped[str] = Column(String, nullable=False)
    sale_price: Mapped[str] = Column(String, nullable=False)
    image_link: Mapped[str] = Column(String, nullable=False)
    brand: Mapped[str] = Column(String, nullable=False)
    availability: Mapped[str] = Column(String, nullable=False)
    stock: Mapped[int] = Column(Integer, nullable=False)
    installments: Mapped[int] = Column(Integer, nullable=False)
    installments_price: Mapped[str] = Column(String, nullable=False)
    custom_fields: Mapped[str] = Column(String, nullable=False)

    # TODO: Modificarlo para que pueda haber un "arbol" de categorías
    category: Mapped[str] = Column(String, nullable=False)

    # Relación de "uno a muchos" con ReviewEntity
    # Mapped[List["ReviewEntity"]] indica que esperamos una lista de ReviewEntity
    # relationship() es la función de SQLAlchemy para definir la relación
    # back_populates="product" vincula a la relación 'product' en ReviewEntity
    reviews: Mapped[List["ReviewEntity"]] = relationship(back_populates="product", cascade="all, delete-orphan") #lazy="selectin")


    def to_schema(self) -> Product:
        return (Product.builder()
                            .set_id(self.id)
                            .set_title(self.title)
                            .set_description(self.description)
                            .set_price(self.price)
                            .set_sale_price(self.sale_price)
                            .set_image_link(self.image_link)
                            .set_brand(self.brand)
                            .set_availability(self.availability)
                            .set_stock(self.stock)
                            .set_installments(self.installments)
                            .set_installments_price(self.installments_price)
                            .set_custom_fields(self.custom_fields)
                            .set_category(self.category)
                            .build())


    def to_schema_with_reviews(self) -> Product:
        product: Product = self.to_schema()
        product.reviews = [r.to_schema() for r in self.reviews]
        return product

    @classmethod
    def from_schema(cls, schema: Product) -> ProductEntity:
        return cls(**schema.__dict__)