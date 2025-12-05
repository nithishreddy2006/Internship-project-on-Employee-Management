from fastapi import FastAPI, HTTPException, Path, Query, Body
from pydantic import BaseModel, Field
from typing import List, Optional

app = FastAPI()

# ---------------------------------------------------------------
#                            MODELS
# ---------------------------------------------------------------

class Employee(BaseModel):
    employee_id: int = Field(..., example=1)
    name: str = Field(..., example="Rajesh")
    department_id: int = Field(..., example=101)
    salary: float = Field(..., example=65000.50)
    email: str = Field(..., example="rajesh@company.com")
    phone: str = Field(..., example="9876543210")

class Department(BaseModel):
    department_id: int = Field(..., example=101)
    name: str = Field(..., example="Engineering")
    location: str = Field(..., example="New York")

class Project(BaseModel):
    project_id: int = Field(..., example=501)
    name: str = Field(..., example="AI Analytics Platform")
    department_id: int = Field(..., example=101)
    budget: float = Field(..., example=120000.00)


# ---------------------------------------------------------------
#                   IN-MEMORY TEMP DATABASE
# ---------------------------------------------------------------

employees: List[Employee] = []
departments: List[Department] = []
projects: List[Project] = []


# ---------------------------------------------------------------
#                     EMPLOYEE ROUTES
# ---------------------------------------------------------------

@app.post("/employees", tags=["Employee"])
def create_employee(
    employee: Employee = Body(
        ...,
        description="Full employee object with all required fields"
    )
):
    employees.append(employee)
    return {"message": "Employee created", "data": employee}

@app.get("/employees", tags=["Employee"])
def get_all_employees(
    min_salary: Optional[float] = Query(None, description="Filter employees by minimum salary", example=50000),
    max_salary: Optional[float] = Query(None, description="Filter employees by maximum salary", example=100000)
):
    result = employees
    if min_salary is not None:
        result = [e for e in result if e.salary >= min_salary]
    if max_salary is not None:
        result = [e for e in result if e.salary <= max_salary]
    return result

@app.get("/employees/{employee_id}", tags=["Employee"])
def get_employee(
    employee_id: int = Path(..., description="Unique employee ID", example=1)
):
    for emp in employees:
        if emp.employee_id == employee_id:
            return emp
    raise HTTPException(status_code=404, detail="Employee not found")

@app.put("/employees/{employee_id}", tags=["Employee"])
def update_employee(
    employee_id: int = Path(..., description="Employee ID to update", example=1),
    employee: Employee = Body(...)
):
    for i, e in enumerate(employees):
        if e.employee_id == employee_id:
            employees[i] = employee
            return {"message": "Employee updated", "data": employee}
    raise HTTPException(status_code=404, detail="Employee not found")

@app.delete("/employees/{employee_id}", tags=["Employee"])
def delete_employee(
    employee_id: int = Path(..., description="Employee ID to delete", example=1)
):
    global employees
    employees = [e for e in employees if e.employee_id != employee_id]
    return {"message": "Employee deleted"}


# ---------------------------------------------------------------
#                     DEPARTMENT ROUTES
# ---------------------------------------------------------------

@app.post("/departments", tags=["Department"])
def create_department(
    department: Department = Body(...)
):
    departments.append(department)
    return {"message": "Department created", "data": department}

@app.get("/departments", tags=["Department"])
def get_all_departments():
    return departments

@app.get("/departments/{department_id}", tags=["Department"])
def get_department(
    department_id: int = Path(..., description="Department ID", example=101)
):
    for dept in departments:
        if dept.department_id == department_id:
            return dept
    raise HTTPException(status_code=404, detail="Department not found")

@app.put("/departments/{department_id}", tags=["Department"])
def update_department(
    department_id: int = Path(..., description="Department ID", example=101),
    department: Department = Body(...)
):
    for i, d in enumerate(departments):
        if d.department_id == department_id:
            departments[i] = department
            return {"message": "Department updated", "data": department}
    raise HTTPException(status_code=404, detail="Department not found")

@app.delete("/departments/{department_id}", tags=["Department"])
def delete_department(
    department_id: int = Path(..., description="Department ID", example=101)
):
    global departments
    departments = [d for d in departments if d.department_id != department_id]
    return {"message": "Department deleted"}


# ---------------------------------------------------------------
#                     PROJECT ROUTES
# ---------------------------------------------------------------

@app.post("/projects", tags=["Project"])
def create_project(
    project: Project = Body(...)
):
    projects.append(project)
    return {"message": "Project created", "data": project}

@app.get("/projects", tags=["Project"])
def get_all_projects(
    min_budget: Optional[float] = Query(None, description="Minimum project budget", example=50000)
):
    if min_budget is not None:
        return [p for p in projects if p.budget >= min_budget]
    return projects

@app.get("/projects/{project_id}", tags=["Project"])
def get_project(
    project_id: int = Path(..., description="Project ID", example=501)
):
    for proj in projects:
        if proj.project_id == project_id:
            return proj
    raise HTTPException(status_code=404, detail="Project not found")

@app.put("/projects/{project_id}", tags=["Project"])
def update_project(
    project_id: int = Path(..., description="Project ID", example=501),
    project: Project = Body(...)
):
    for i, p in enumerate(projects):
        if p.project_id == project_id:
            projects[i] = project
            return {"message": "Project updated", "data": project}
    raise HTTPException(status_code=404, detail="Project not found")

@app.delete("/projects/{project_id}", tags=["Project"])
def delete_project(
    project_id: int = Path(..., description="Project ID", example=501)
):
    global projects
    projects = [p for p in projects if p.project_id != project_id]
    return {"message": "Project deleted"}

