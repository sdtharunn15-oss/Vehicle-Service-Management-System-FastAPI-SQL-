Vehicle Service Management System

Overview

The Vehicle Service Management System is a backend application built using FastAPI, SQLAlchemy, and SQLite. It helps manage customers, vehicles, and service requests in a vehicle service center. The system maintains customer records, vehicle details, service history, and service status while enforcing business rules.



Tech Stack

- Python 3.x
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Uvicorn

---

Features

 Customer Management
- Add Customer
- View Customers
- Update Customer
- Delete Customer

 Vehicle Management
- Add Vehicle
- View Vehicles
- Update Vehicle Details
- Delete Vehicle

 Service Request Management
- Create Service Request
- Update Service Status
- View Service History
- Get Service Details

 Business Rules
- Vehicle cannot be added for a non-existing customer.
- Service request cannot be created for a non-existing vehicle.
- Service cost must be greater than 0.
- Completed service requests cannot be edited.



 Database Schema

 Customers Table

| Column | Type |
|----------|---------|
| id | Integer (Primary Key) |
| name | String |
| phone | String |
| email | String |

 Vehicles Table

| Column | Type |
|----------|---------|
| id | Integer (Primary Key) |
| vehicle_number | String |
| brand | String |
| model | String |
| customer_id | Integer (Foreign Key) |

 Service Requests Table

| Column | Type |
|----------|---------|
| id | Integer (Primary Key) |
| vehicle_id | Integer (Foreign Key) |
| service_type | String |
| service_cost | Float |
| service_date | Date |
| status | String |



 API Endpoints

 Customer APIs

| Method | Endpoint | Description |
|----------|------------|-------------|
| POST | /customers | Add Customer |
| GET | /customers | Get All Customers |
| PUT | /customers/{id} | Update Customer |
| DELETE | /customers/{id} | Delete Customer |

 Vehicle APIs

| Method | Endpoint | Description |
|----------|------------|-------------|
| POST | /vehicles | Add Vehicle |
| GET | /vehicles | Get All Vehicles |
| PUT | /vehicles/{id} | Update Vehicle |
| DELETE | /vehicles/{id} | Delete Vehicle |

 Service Request APIs

| Method | Endpoint | Description |
|----------|------------|-------------|
| POST | /services | Create Service Request |
| GET | /services | View Service History |
| GET | /services/{id} | Get Service Details |
| PUT | /services/{id} | Update Service Status |



 SQL Tasks Implemented

1. Find customers with multiple vehicles.
2. Calculate total service revenue.
3. List vehicles with the highest number of services.
4. Generate monthly service reports.
5. Display pending service requests.
6. Rank customers by total service spending using Window Functions.



Installation & Setup

 1. Clone the Repository

bash
git clone <repository-url>
cd Vehicle_Service_Management


2. Create Virtual Environment

bash
python -m venv venv


 3. Activate Virtual Environment

 Windows

bash
venv\Scripts\activate


 4. Install Dependencies

bash
pip install fastapi uvicorn sqlalchemy pydantic email-validator


 5. Run the Application

bash
uvicorn main:app --reload


 6. Access Swagger Documentation

Open your browser and visit:

http://127.0.0.1:8000/docs



Project Structure

text
Vehicle_Service_Management/
│
├── main.py
├── models.py
├── schemas.py
├── database.py
├── service.db
├── queries.sql
├── requirements.txt
└── README.md




 Sample Data

 Customer
json
{
  "name": "Tharun",
  "phone": "9876543210",
  "email": "tharun@gmail.com"
}


Vehicle

json
{
  "vehicle_number": "TN01AB1234",
  "brand": "Honda",
  "model": "Shine",
  "customer_id": 1
}


 Service Request

json
{
  "vehicle_id": 1,
  "service_type": "Oil Change",
  "service_cost": 1500,
  "service_date": "2026-06-03",
  "status": "Completed"
}




 Future Enhancements (Bonus Features)

- JWT Authentication
- Pagination
- Search by Customer Name
- Search by Vehicle Number
- Soft Delete Functionality


Author

Tharun

Vehicle Service Management System using FastAPI, SQLAlchemy, and SQLite.
