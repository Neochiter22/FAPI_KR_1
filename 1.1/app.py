from fastapi import FastAPI


app = FastAPI(title="Task 1.1")


@app.get("/")
def read_root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}
