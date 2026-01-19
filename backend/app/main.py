from fastapi import FastAPI
from api.router import router

app = FastAPI(title="Sentiment Analysis")

app.include_router(router=router)
