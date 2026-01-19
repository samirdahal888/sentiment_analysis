from core import sentiment_pipeline

def analyze_sentiment(text:str):
    result = sentiment_pipeline(text)[0]
    return {
        'label': result['label'],
        "score": result['score']
    }