from fastapi import FastAPI, HTTPException
from models import Expense
from database import init_db

app = FastAPI(title="Expense Tracker API")

init_db()

expenses = []


@app.get("/")
def home():
    return {"message": "Expense Tracker API is running"}


@app.get("/expenses")
def get_expenses():
    return expenses


@app.post("/expenses")
def add_expense(expense: Expense):
    expenses.append(expense.dict())
    return {"message": "Expense added successfully", "expense": expense}

@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    raise HTTPException(status_code=404, detail="Expense not found")


@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, updated_expense: Expense):
    for i in range(len(expenses)):
        if expenses[i]["id"] == expense_id:
            expenses[i] = updated_expense.dict()
            return {"message": "Expense updated"}
    raise HTTPException(status_code=404, detail="Expense not found")

@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    raise HTTPException(status_code=404, detail="Expense not found")


@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, updated_expense: Expense):
    for i in range(len(expenses)):
        if expenses[i]["id"] == expense_id:
            expenses[i] = updated_expense.dict()
            return {"message": "Expense updated"}
    raise HTTPException(status_code=404, detail="Expense not found")

@app.get("/analytics/monthly")
def monthly_total():
    total = sum(expense["amount"] for expense in expenses)
    return {"monthly_total": total}