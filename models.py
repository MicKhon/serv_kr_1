from pydantic import BaseModel, field_validator

BAD_WORDS = ["кринж", "рофл", "вайб"]

class Feedback(BaseModel):
    name: str
    message: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        if not (2 <= len(v) <= 50):
            raise ValueError("name length must be between 2 and 50 characters")
        return v

    @field_validator("message")
    @classmethod
    def validate_message(cls, v: str) -> str:
        if not (10 <= len(v) <= 500):
            raise ValueError("message length must be between 10 and 500 characters")
        lower_msg = v.lower()
        if any(bad in lower_msg for bad in BAD_WORDS):
            raise ValueError("Использование недопустимых слов")
        return v
