from pydantic import BaseModel
from typing import Optional

class Expense(BaseModel):
    id: int               
    title: str            
    amount: float         
    category: str         
    month: str           

class ExpenseUpdate(BaseModel):
    title: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[str] = None
    month: Optional[str] = None