from pydantic import BaseModel


class SentimentResponse(BaseModel):
    label: str
    score: float


class SentimentRequest(BaseModel):
    text: str
