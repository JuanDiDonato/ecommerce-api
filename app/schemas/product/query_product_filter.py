from dataclasses import dataclass
from pydantic import BaseModel

from app.schemas.product.product_filter import FilterClause


@dataclass
class QueryFilter(BaseModel):
    filter: FilterClause