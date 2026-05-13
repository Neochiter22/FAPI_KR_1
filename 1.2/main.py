from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse


app = FastAPI(title="Task 1.2")
BASE_DIR = Path(__file__).resolve().parent


@app.get("/")
def get_index_page():
    return FileResponse(BASE_DIR / "index.html", media_type="text/html")
