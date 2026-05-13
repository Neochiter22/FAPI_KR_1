from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(title="Task 1.3")


class CalculateRequest(BaseModel):
    num1: float
    num2: float


@app.post("/calculate")
def calculate(data: CalculateRequest):
    result = data.num1 + data.num2

    if result.is_integer():
        result = int(result)

    return {"result": result}
