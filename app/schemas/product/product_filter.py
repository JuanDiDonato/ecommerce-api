from dataclasses import dataclass
from typing import Literal, Union, List, Optional
from pydantic import BaseModel

LogicalOperator = Literal['and', 'or']


@dataclass
class SimpleCondition(BaseModel):
    field: str
    operator: Literal['eq', 'ne', 'gt', 'lt', 'like', 'in']
    value: Union[str, int, float, List[Union[str, int, float]]]


@dataclass
class FilterClause(BaseModel):
    operator: Optional[LogicalOperator] = None
    conditions: Optional[List[Union['FilterClause', SimpleCondition]]] = None


FilterClause.model_rebuild()
