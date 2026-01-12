from datetime import datetime, date, time
from typing import Optional

from sqlmodel import SQLModel, Field, Relationship

from app.models.customer import Customer


class OrderBase(SQLModel):
    external_order_id: str = Field(default=None, index=True, description="Order ID from external system")
    external_order_date: Optional[date] = Field(default=None, index=True,
                                                description="Date the order was placed externally")

    planned_delivery_date: Optional[date] | None = Field(default=None, index=True, description="Planned delivery date")
    delivery_time_window_start: Optional[time] | None = Field(default=None, description="Start of delivery time window")
    delivery_time_window_end: Optional[time] | None = Field(default=None, description="End of delivery time window")
    weight: float = Field(description="Weight of the order")  # VRP constraint
    priority: Optional[int] = Field(default=1, description="Priority of delivery, higher is more urgent")
    customer_id: int | None = Field(default=None, description="Customer ID", foreign_key="customers.id")


class ReadOrder(OrderBase):
    pass

class CreateOrder(OrderBase):
    pass

class UpdateOrder(OrderBase):
    pass

class ReadOrderWithRelationship(OrderBase):
    customer: Customer | None = Relationship(back_populates="orders")

class Order(OrderBase, table=True):
    __tablename__ = "orders"
    # ------------------
    # Core Identity
    # ------------------
    id: Optional[int] = Field(default=None, primary_key=True)

    # Order Status
    status: str = Field(default="pending", description="Status: pending, assigned, en route, delivered, cancelled")

    # ------------------
    # Lifecycle Analytics
    # ------------------
    created_at: datetime = Field(default_factory=datetime.utcnow, index=True)
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column_kwargs={"onupdate": datetime.utcnow},
    )
