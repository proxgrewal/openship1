from app.api.v1.generic_router_v1 import create_crud_router
from app.models.vehicle import Vehicle, VehicleCreate, VehicleRead, VehicleUpdate

router = create_crud_router(
    model=Vehicle,
    create_schema=VehicleCreate,
    update_schema=VehicleUpdate,
    read_schema=VehicleRead,
    path="/vehicles",
    tags=["Vehicles"],
)