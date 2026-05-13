from fastapi import FastAPI

from models import Feedback


app = FastAPI(title="Task 2.2")
feedbacks: list[Feedback] = []


@app.post("/feedback")
def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)

    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}


@app.get("/feedback")
def get_feedbacks():
    return feedbacks
