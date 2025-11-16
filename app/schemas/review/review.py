from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime


@dataclass
class Review:
    product_id: int
    description: str
    score: float
    date: str
    likes: int

    @classmethod
    def builder(cls):
        return ReviewBuilder()


class ReviewBuilder:

    def __init__(self):
        self.product_id: int = 0
        self.description: str = ""
        self.score: float = 0.0
        self.date: str = datetime.today().strftime('%Y-%m-%d')
        self.likes: int = 0

    def set_product_id(self, value: int) -> ReviewBuilder:
        self.product_id = value
        return self

    def set_description(self, value: str) -> ReviewBuilder:
        self.description = value
        return self

    def set_score(self, value: str) -> ReviewBuilder:
        self.score = value
        return self

    def set_likes(self, value: int) -> ReviewBuilder:
        self.likes = value
        return self

    def set_date(self, value: datetime) -> ReviewBuilder:
        self.date = str(value)
        return self

    def build(self) -> Review:
        return Review(
            self.product_id,
            self.description,
            self.score,
            self.date,
            self.likes
        )
