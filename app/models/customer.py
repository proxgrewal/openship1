from datetime import datetime
from typing import Optional

from pydantic import model_validator
from sqlmodel import SQLModel, Field, Relationship

from app.services.ORSService import ORSService


# 1. THE BASE (Schema)
# This contains shared fields. 'table=False' by default.
class CustomerBase(SQLModel):
    name: str
    address: str
    postal_code: str
    city: str
    latitude: Optional[float] = Field(default=None, index=True)
    longitude: Optional[float] = Field(default=None, index=True)
    time_window_start: int = Field(default=3600)
    time_window_end: int = Field(default=75600)
    service_duration: int = Field(default=900)

# 2. THE DATA ENTRY (Schema)
# This is what you use in FastAPI: def create_customer(customer: CustomerCreate)
class CustomerCreate(CustomerBase):
    @model_validator(mode="after")
    def convert_address(self) -> "CustomerCreate":
        if self.address:
            # Logic: Convert address to coordinates
            print(f"DEBUG: Converting address: {self.address}")

            coordinates = ORSService().geocode_address(self.address)

            # Simulated coordinates
            self.latitude = coordinates[1]
            self.longitude = coordinates[0]
        return self

class CustomerRead(CustomerBase):
    id: int
    orders: list["Order"] = Relationship(back_populates="customers")

class CustomerUpdate(CustomerBase):
    pass

# 3. THE DATABASE TABLE (Model)
# This adds the hidden fields and creates the actual DB table.
class Customer(CustomerBase, table=True):
    __tablename__ = "customers"
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column_kwargs={"onupdate": datetime.utcnow},
    )