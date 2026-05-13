import re

from pydantic import BaseModel, Field, field_validator


class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def check_bad_words(cls, value: str) -> str:
        bad_words_pattern = r"\b(кринж\w*|рофл\w*|вайб\w*)\b"

        if re.search(bad_words_pattern, value.lower()):
            raise ValueError("Использование недопустимых слов")

        return value
