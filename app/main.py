from fastapi import FastAPI,status, HTTPException
import random

app = FastAPI()



expenses = {
    {"id": 1, "amount": 20, "description": "cosmetics amount"},
    {"id": 2, "amount": 30, "description": "clothes amount"},
    {"id": 3, "amount": 40, "description": "shoes amount"},
    {"id": 4, "amount": 50, "description": "cars amount"},
    {"id": 5, "amount": 14, "description": "flowers amount"},
}


@app.post("/expenses", status_code=status.HTTP_201_CREATED)
def create_expense(description: str, amount: float,):
   expense_obj = {"id": random.randint(6,100), "description": description, "amount": amount}
   expenses.append(expense_obj)
   return expense_obj


@app.get("/expenses")
def retrieve_expenses():
    return expenses


@app.get("/expenses/{expenses_id}")
def retrieve_expense_detail(expenses_id:int):
    for expense in expenses:
        if expense["id"] == expenses_id:
         return expense
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")


@app.put("/expenses/{expenses_id}",status_code=status.HTTP_200_OK)
def update_expense_detail(expenses_id:int, description: str,amount: float):
    for expense in expenses:
        if expense["id"] == expenses_id:
           expense["description"] = description
           expense["amount"] = amount
           return expense
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")


@app.delete("/expenses/{expenses_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_expense(expenses_id:int):
    for expense in expenses:
        if expense ["id"] == expenses_id:
            expenses.remove(expense)
            
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Expense not found")












@app.get("/")
def root():
    return{"message": "Hello World!"}