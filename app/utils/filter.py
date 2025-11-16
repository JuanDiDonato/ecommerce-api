from sqlalchemy import Column, Table, BinaryExpression
from sqlalchemy.sql import expression as sa_exp
from typing import Any, Union, Optional

from app.models.product import ProductEntity
from app.schemas.product.product_filter import SimpleCondition, FilterClause

OPERATOR_MAP: dict[str, str] = {
    'eq': '__eq__',  # ==
    'ne': '__ne__',  # !=
    'gt': '__gt__',  # >
    'lt': '__lt__',  # <
    'ge': '__ge__',  # >= (usamos 'ge' para 'greater or equal')
    'le': '__le__',  # <= (usamos 'le' para 'less or equal')
    'like': 'like',  # LIKE
    'in': 'in_',  # IN
}


class ProductFilterUtils:


    @staticmethod
    def translate_condition(condition: Union[SimpleCondition, FilterClause], model: Table,) ->  Optional[BinaryExpression[ProductEntity]]:

        if isinstance(condition, SimpleCondition):
            return ProductFilterUtils._translate_simple_query(model, condition)
        elif isinstance(condition, FilterClause):
            return ProductFilterUtils._translate_filter(model, condition)
        return None

    @staticmethod
    def _translate_simple_query(model: Table, condition: SimpleCondition):
        column: Optional[Column] = getattr(model.columns, condition.field, None)
        if column is None:
            raise ValueError(f"Unknown column: {condition.field}")

        operator_method: str = OPERATOR_MAP.get(condition.operator)
        if not operator_method:
            raise ValueError(f"Unknown operator: {condition.operator}")

        # Ejecutar el operador en la columna
        # Por ejemplo: getattr(column, '__gt__')(500) -> column > 500
        sa_method: Any = getattr(column, operator_method)

        if condition.operator == 'like' and isinstance(condition.value, str):
            return sa_method(f"%{condition.value}%")

        return sa_method(condition.value)

    @staticmethod
    def _translate_filter(model: Table, condition: FilterClause):
        if not condition.operator or not condition.conditions:
            return None

        translated_conditions: list[Optional[BinaryExpression[ProductEntity]]] = [ProductFilterUtils.translate_condition(c, model) for c in condition.conditions]
        filter_translated_conditions: list[BinaryExpression[ProductEntity]] = list(filter(lambda x : x is not None, translated_conditions))

        if not filter_translated_conditions:
            return None

        if condition.operator == 'and':
            return sa_exp.and_(*filter_translated_conditions)
        elif condition.operator == 'or':
            return sa_exp.or_(*filter_translated_conditions)
        return None