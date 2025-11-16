from __future__ import annotations

from datetime import datetime
from typing import Optional, Any

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, relationship


from app.config.database import Base
from app.schemas.review.review import Review


class ReviewEntity(Base):
    __tablename__ = "review" # Define el nombre de la tabla explícitamente

    id: Mapped[int] = Column(Integer, primary_key=True)
    description: Mapped[str] = Column(String, nullable=False)
    score: Mapped[float] = Column(Float, nullable=False)
    date: Mapped[str] = Column(DateTime, nullable=False)
    likes: Mapped[int] = Column(Integer, nullable=False)

    # Clave foránea que apunta a product.id
    product_id: Mapped[int] = Column(Integer, ForeignKey("product.id"), nullable=False)

    # Relación de "muchos a uno" con ProductEntity
    # Mapped[Optional["ProductEntity"]] indica que esperamos un ProductEntity (o None)
    # back_populates="reviews" vincula a la relación 'reviews' en ProductEntity
    product: Mapped[Optional["ProductEntity"]] = relationship(back_populates="reviews")


    def to_schema(self) -> Review:
        return (Review.builder()
                .set_product_id(self.product_id)
                .set_description(self.description)
                .set_date(self.date)
                .set_likes(self.likes)
                .set_score(self.score)
                .build())

    @classmethod
    def from_schema(cls, schema: Review) -> ReviewEntity:
        date: datetime = datetime.strptime(schema.date, "%Y-%m-%d")
        schema_as_dict: dict[str, Any] = schema.__dict__
        schema_as_dict["date"] = date
        return cls(**schema_as_dict)