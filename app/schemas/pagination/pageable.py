from __future__ import annotations
from dataclasses import dataclass
from typing import TypeVar, Generic, List, Any

T = TypeVar('T')


@dataclass
class Pageable:
    skip: int
    page: int
    size: int

    @property
    def limit(self) -> int:
        return self.size


@dataclass
class PaginatedResponse(Generic[T]):
    total_pages: int
    size: int
    page: int
    data: List[T]

    @classmethod
    def builder(cls) -> PaginationResponseBuilder[T]:
        return PaginationResponseBuilder()


class PaginationResponseBuilder(Generic[T]):
    _total_pages: int = 0
    _size: int = 0
    _page: int = 0
    _data: list[T] = []

    def set_total_pages(self, value: int) -> PaginationResponseBuilder:
        self._total_pages = value
        return self

    def set_size(self, value: int) -> PaginationResponseBuilder:
        self._size = value
        return self

    def set_page(self, value: int) -> PaginationResponseBuilder:
        self._page = value
        return self

    def set_data(self, value: list[Any]) -> PaginationResponseBuilder:
        self._data = value
        return self

    def build(self) -> PaginatedResponse[T]:
        return PaginatedResponse(
            size=self._size,
            page=self._page,
            total_pages=self._total_pages,
            data=self._data
        )
