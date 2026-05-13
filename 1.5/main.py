from fastapi import FastAPI

from models import User


app = FastAPI(title="Task 1.5")


@app.post("/user")
def check_user_age(user: User):
    user_data = user.model_dump()
    user_data["is_adult"] = user.age >= 18

    return user_data
