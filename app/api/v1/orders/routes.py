from app.api.v1.generic_router_v1 import create_crud_router
from app.models.order import Order, CreateOrder, UpdateOrder, ReadOrder, ReadOrderWithRelationship

router = create_crud_router(
    model=Order,
    create_schema=CreateOrder,
    update_schema=UpdateOrder,
    read_schema=ReadOrderWithRelationship,
    path="/orders",
    tags=["Orders"],
)