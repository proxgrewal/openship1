from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


# 1. Shared Fields (API and DB)
class VehicleBase(SQLModel):
    name: str
    capacity: int = Field(default=0, description="Maximum load capacity")


# 2. API Input Schema (POST /vehicles)
class VehicleCreate(VehicleBase):
    """Fields required to create a vehicle. No ID or timestamps."""
    pass

class VehicleRead(VehicleBase):
    id: int
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    status: Optional[str] = None


# 3. API Update Schema (PATCH /vehicles)
class VehicleUpdate(SQLModel):
    """All fields optional for partial updates."""
    name: Optional[str] = None
    capacity: Optional[int] = None
    current_load: Optional[float] = None
    status: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


# 4. The Database Table
class Vehicle(VehicleBase, table=True):
    __tablename__ = "vehicles"
    id: Optional[int] = Field(default=None, primary_key=True)

    current_load: Optional[float] = Field(default=0, description="Current load")

    # Optional Geolocation
    latitude: Optional[float] = Field(default=None, index=True)
    longitude: Optional[float] = Field(default=None, index=True)

    status: str = Field(default="", description="Current status")

    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column_kwargs={"onupdate": datetime.utcnow},
    )