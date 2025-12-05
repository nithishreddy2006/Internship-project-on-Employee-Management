from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

# ----------------------------
#  ENTITY MODELS
# ----------------------------

class Employee(BaseModel):
    employee_id: int
    name: str
    department_id: int
    salary: float
    email: str
    phone: str

class Department(BaseModel):
    department_id: int
    name: str
    location: str

class Project(BaseModel):
    project_id: int
    name: str
    department_id: int
    budget: float


# ----------------------------
#  IN-MEMORY DATA STORAGE
# ----------------------------

employees: List[Employee] = []
departments: List[Department] = []
projects: List[Project] = []


# ----------------------------
#  EMPLOYEE SERVICES
# ----------------------------

@app.post("/employees")
def add_employee(emp: Employee):
    employees.append(emp)
    return {"message": "Employee added", "data": emp}

@app.get("/employees")
def get_employees():
    return employees

@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    for emp in employees:
        if emp.employee_id == employee_id:
            return emp
    raise HTTPException(status_code=404, detail="Employee not found")

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id: int):
    global employees
    employees = [e for e in employees if e.employee_id != employee_id]
    return {"message": "Employee deleted"}


# ----------------------------
#  DEPARTMENT SERVICES
# ----------------------------

@app.post("/departments")
def add_department(dept: Department):
    departments.append(dept)
    return {"message": "Department added", "data": dept}

@app.get("/departments")
def get_departments():
    return departments

@app.get("/departments/{department_id}")
def get_department(department_id: int):
    for dept in departments:
        if dept.department_id == department_id:
            return dept
    raise HTTPException(status_code=404, detail="Department not found")


# ----------------------------
#  PROJECT SERVICES
# ----------------------------

@app.post("/projects")
def add_project(proj: Project):
    projects.append(proj)
    return {"message": "Project added", "data": proj}

@app.get("/projects")
def get_projects():
    return projects

@app.get("/projects/{project_id}")
def get_project(project_id: int):
    for proj in projects:
        if proj.project_id == project_id:
            return proj
    raise HTTPException(status_code=404, detail="Project not found")

@app.delete("/projects/{project_id}")
def delete_project(project_id: int):
    global projects
    projects = [p for p in projects if p.project_id != project_id]
    return {"message": "Project deleted"}
