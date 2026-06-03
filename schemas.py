from pydantic import BaseModel, EmailStr
from datetime import date


# Customer Schema
class CustomerCreate(BaseModel):
    name: str
    phone: str
    email: EmailStr


# Vehicle Schema
class VehicleCreate(BaseModel):
    vehicle_number: str
    brand: str
    model: str
    customer_id: int


# Service Request Schema
class ServiceCreate(BaseModel):
    vehicle_id: int
    service_type: str
    service_cost: float
    service_date: date
    status: str