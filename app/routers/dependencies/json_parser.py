import json
from typing import Any

from fastapi import Form

from app.schemas.product.product import Product


def json_form_to_product(product: str = Form(...)) -> Product:
    try:
        product_as_dict: dict[str, Any] = json.loads(product)
        return Product(**product_as_dict)
    except json.JSONDecodeError as e:
        raise ValueError(f"Product is a invalid JSON: {e}")
