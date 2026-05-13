from fastapi import FastAPI


server = FastAPI(title="Task 1.1 renamed variable")


@server.get("/")
def read_root():
    return {"message": "Авторелоад действительно работает"}
