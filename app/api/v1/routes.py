from fastapi import APIRouter
from app.api.v1.vehicles.routes import router as vehicles_router
from app.api.v1.customers.routes import router as customers_router
from app.api.v1.orders.routes import router as orders_router

router = APIRouter()

router.include_router(vehicles_router)
router.include_router(customers_router)
router.include_router(orders_router)