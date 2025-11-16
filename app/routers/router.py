from fastapi import APIRouter

from app.routers.products.product import router as product_router
from app.routers.reviews.review import router as review_router

router: APIRouter = APIRouter()

router.include_router(product_router, prefix="/products")
router.include_router(review_router, prefix="/reviews")