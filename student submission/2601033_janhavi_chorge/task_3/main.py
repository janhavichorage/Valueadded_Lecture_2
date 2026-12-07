from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

@app.get("/health")
def health_check():
    return{

    "message": "I am fine"}
class CalculatorInput(BaseModel):
    num1:int
    num2:int

@app.post("/add")
def add (data:CalculatorInput):
    return{

        "result":data.num1 + data.num2
    }
