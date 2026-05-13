from fastapi import FastAPI

from models import Feedback


app = FastAPI(title="Task 2.1")
feedbacks: list[Feedback] = []


@app.post("/feedback")
def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)

    return {"message": f"Feedback received. Thank you, {feedback.name}."}


@app.get("/feedback")
def get_feedbacks():
    return feedbacks
