from fastapi import FastAPI

from models import User


app = FastAPI(title="Task 1.4")
current_user = User(name="Никита Евтенко", id=1)


@app.get("/users")
def get_user():
    return current_user
