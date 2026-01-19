from fastapi import APIRouter
from schema import SentimentRequest, SentimentResponse
from services import analyze_sentiment


router = APIRouter()


@router.post("/sentiment", response_model=SentimentResponse)
def sentiment_analysis(request: SentimentRequest):
    return analyze_sentiment(request.text)
