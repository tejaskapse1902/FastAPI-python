from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os

class Employee(BaseModel):
    name: str
    position: str
    salary: float = 0.0
    designation: str
        
class Developer(Employee):
    programming_language: str
    experience_years: int

app = FastAPI()

DATA_FILE = 'data.json'

## READ DATA
def read_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, 'r') as file:
        return json.load(file)
    
## WRITE DATA
def write_data(data):
    with open(DATA_FILE, 'w') as file:
        json.dump(data, file, indent=4)
    
# ROOT ENDPOINT (GET)
@app.get("/")
def read_root():
    return {"message": "Welcome to the Employee Management System"}

# CREATE EMPLOYEE (POST)
@app.post("/employees")
def create_employee(employee: Employee):
    data = read_data()

    for emp in data:
        if emp["name"].lower() == employee.name.lower():
            raise HTTPException(status_code=400, detail="Employee already exists")

    record = employee.dict()
    record["role"] = "employee"
    data.append(record)
    write_data(data)

    return {"message": "Employee created", "data": record}

# CREATE DEVELOPER (POST)
@app.post("/developers")
def create_developer(developer: Developer):
    data = read_data()

    for emp in data:
        if emp["name"].lower() == developer.name.lower():
            raise HTTPException(status_code=400, detail="Employee already exists")

    record = developer.dict()
    record["role"] = "developer"
    data.append(record)
    write_data(data)

    return {"message": "Developer created", "data": record}


# READ ALL (GET)
@app.get("/read_employees")
def get_all_employees():
    return read_data()


# READ ONE (GET)
@app.get("/employees/{employee_name}", response_model=Employee)
def get_employee(employee_name: str):
    employees = read_data()

    for emp in employees:
        if emp["name"].lower() == employee_name.lower():
            return emp

    raise HTTPException(status_code=404, detail="Employee not found")

# UPDATE (PUT)
@app.put("/employees/{employee_name}")
def update_employee(employee_name: str, updated_employee: Employee):
    employees = read_data()

    for index, emp in enumerate(employees):
        if emp["name"].lower() == employee_name.lower():
            employees[index] = updated_employee.dict()
            write_data(employees)
            return {"message": "Employee updated successfully"}

    raise HTTPException(status_code=404, detail="Employee not found")

# DELETE (DELETE)
@app.delete("/employees/{employee_name}")
def delete_employee(employee_name: str):
    employees = read_data()

    for index, emp in enumerate(employees):
        if emp["name"].lower() == employee_name.lower():
            employees.pop(index)
            write_data(employees)
            return {"message": "Employee deleted successfully"}

    raise HTTPException(status_code=404, detail="Employee not found")