from fastapi import FastAPI
import uvicorn
from dal import Dal as d
from connection import Collection

app = FastAPI()


@app.get("/employees/engineering/high-salary")
def return_employee():
    return d.get_engineering_high_salary_employees(Collection)

@app.get("/employees/by-age-and-role")
def return_employee_result():
    return d.get_employees_by_age_and_role(Collection)

@app.get("/employees/top-seniority")
def return_employee_result():
    return d.get_top_seniority_employees_excluding_hr(Collection)

@app.get("/employees/age-or-seniority")
def return_employee_result():
    return d.get_employees_by_age_or_seniority(Collection)

@app.get("/employees/managers/excluding-departments")
def return_employee_result():
    return d.get_managers_excluding_departments(Collection)

@app.get("/employees/by-lastname-and-age")
def return_employee_result():
    return d.get_employees_by_lastname_and_age(Collection)


if __name__=="__main__":
    uvicorn.run("main:app",host="127.0.0.1",port=8000,reload=True)