from app.api.v1.generic_router_v1 import create_crud_router
from app.models.customer import Customer, CustomerCreate, CustomerRead, CustomerUpdate


router = create_crud_router(
    model=Customer,
    create_schema=CustomerCreate,
    update_schema=CustomerUpdate,
    read_schema=CustomerRead,
    path="/customers",
    tags=["Customers"]
)
