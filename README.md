Employee–Department–Project Management API

A FastAPI-based REST API for managing Employees, Departments, and Projects with in-memory data storage.

🚀 Features

Add, update, retrieve, and delete Employees

Create and fetch Departments

Create and fetch Projects

In-memory data storage (no database required)

Fully typed using Pydantic models

Simple and clean API structure

📂 Project Structure
.
├── main.py
└── README.md

🛠️ Tech Stack

FastAPI

Pydantic

Python 3.9+

Uvicorn (for running the server)

▶️ How to Run the Application
1. Install dependencies
pip install fastapi uvicorn

2. Run the FastAPI server
uvicorn main:app --reload

3. Open API Docs (Swagger UI)

Navigate to:

📌 http://127.0.0.1:8000/docs

📌 API Endpoints
EMPLOYEE ROUTES
➕ Create Employee

POST /employees
Body Example:

{
  "employee_id": 1,
  "name": "Rajesh",
  "department_id": 20,
  "salary": 65000,
  "email": "rajesh@company.com",
  "phone": "9876543210"
}

📄 Get All Employees

GET /employees

🔎 Get Employee by ID

GET /employees/{employee_id}

❌ Delete Employee

DELETE /employees/{employee_id}

DEPARTMENT ROUTES
➕ Add Department

POST /departments

📄 Get All Departments

GET /departments

🔎 Get Department by ID

GET /departments/{department_id}

PROJECT ROUTES
➕ Add Project

POST /projects

📄 Get All Projects

GET /projects

🔎 Get Project by ID

GET /projects/{project_id}

❌ Delete Project

DELETE /projects/{project_id}

🧪 Sample cURL Requests
Create Employee
curl -X POST "http://127.0.0.1:8000/employees" \
-H "Content-Type: application/json" \
-d '{"employee_id":1,"name":"Rajesh","department_id":20,"salary":65000,"email":"rajesh@company.com","phone":"9876543210"}'
