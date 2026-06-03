from fastapi import FastAPI, HTTPException
from database import SessionLocal, engine, Base
from models import Customer, Vehicle, ServiceRequest
from schemas import CustomerCreate, VehicleCreate, ServiceCreate

app = FastAPI(title="Vehicle Service Management System")

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Vehicle Service Management System"}


# ==========================
# CUSTOMER APIs
# ==========================

@app.post("/customers")
def add_customer(customer: CustomerCreate):
    db = SessionLocal()

    new_customer = Customer(
        name=customer.name,
        phone=customer.phone,
        email=customer.email
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return new_customer


@app.get("/customers")
def get_customers():
    db = SessionLocal()
    return db.query(Customer).all()


@app.put("/customers/{customer_id}")
def update_customer(customer_id: int, customer: CustomerCreate):
    db = SessionLocal()

    existing_customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not existing_customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    existing_customer.name = customer.name
    existing_customer.phone = customer.phone
    existing_customer.email = customer.email

    db.commit()
    db.refresh(existing_customer)

    return existing_customer


@app.delete("/customers/{customer_id}")
def delete_customer(customer_id: int):
    db = SessionLocal()

    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    db.delete(customer)
    db.commit()

    return {"message": "Customer deleted successfully"}


# ==========================
# VEHICLE APIs
# ==========================

@app.post("/vehicles")
def add_vehicle(vehicle: VehicleCreate):
    db = SessionLocal()

    customer = db.query(Customer).filter(
        Customer.id == vehicle.customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    new_vehicle = Vehicle(
        vehicle_number=vehicle.vehicle_number,
        brand=vehicle.brand,
        model=vehicle.model,
        customer_id=vehicle.customer_id
    )

    db.add(new_vehicle)
    db.commit()
    db.refresh(new_vehicle)

    return new_vehicle


@app.get("/vehicles")
def get_vehicles():
    db = SessionLocal()
    return db.query(Vehicle).all()


@app.put("/vehicles/{vehicle_id}")
def update_vehicle(vehicle_id: int, vehicle: VehicleCreate):
    db = SessionLocal()

    existing_vehicle = db.query(Vehicle).filter(
        Vehicle.id == vehicle_id
    ).first()

    if not existing_vehicle:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    existing_vehicle.vehicle_number = vehicle.vehicle_number
    existing_vehicle.brand = vehicle.brand
    existing_vehicle.model = vehicle.model
    existing_vehicle.customer_id = vehicle.customer_id

    db.commit()
    db.refresh(existing_vehicle)

    return existing_vehicle


@app.delete("/vehicles/{vehicle_id}")
def delete_vehicle(vehicle_id: int):
    db = SessionLocal()

    vehicle = db.query(Vehicle).filter(
        Vehicle.id == vehicle_id
    ).first()

    if not vehicle:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    db.delete(vehicle)
    db.commit()

    return {"message": "Vehicle deleted successfully"}


# ==========================
# SERVICE APIs
# ==========================

@app.post("/services")
def create_service(service: ServiceCreate):
    db = SessionLocal()

    vehicle = db.query(Vehicle).filter(
        Vehicle.id == service.vehicle_id
    ).first()

    if not vehicle:
        raise HTTPException(
            status_code=404,
            detail="Vehicle not found"
        )

    if service.service_cost <= 0:
        raise HTTPException(
            status_code=400,
            detail="Service cost must be greater than 0"
        )

    new_service = ServiceRequest(
        vehicle_id=service.vehicle_id,
        service_type=service.service_type,
        service_cost=service.service_cost,
        service_date=service.service_date,
        status=service.status
    )

    db.add(new_service)
    db.commit()
    db.refresh(new_service)

    return new_service


@app.get("/services")
def get_services():
    db = SessionLocal()
    return db.query(ServiceRequest).all()


@app.get("/services/{service_id}")
def get_service(service_id: int):
    db = SessionLocal()

    service = db.query(ServiceRequest).filter(
        ServiceRequest.id == service_id
    ).first()

    if not service:
        raise HTTPException(
            status_code=404,
            detail="Service not found"
        )

    return service


@app.put("/services/{service_id}")
def update_service(service_id: int, service: ServiceCreate):
    db = SessionLocal()

    existing_service = db.query(ServiceRequest).filter(
        ServiceRequest.id == service_id
    ).first()

    if not existing_service:
        raise HTTPException(
            status_code=404,
            detail="Service not found"
        )

    if existing_service.status == "Completed":
        raise HTTPException(
            status_code=400,
            detail="Completed services cannot be edited"
        )

    existing_service.service_type = service.service_type
    existing_service.service_cost = service.service_cost
    existing_service.service_date = service.service_date
    existing_service.status = service.status

    db.commit()
    db.refresh(existing_service)

    return existing_service