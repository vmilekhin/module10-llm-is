from contextlib import asynccontextmanager
from typing import Literal

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from rag import Index
from tools_demo import count_events


@asynccontextmanager
async def lifespan(app):
    app.state.index = Index()
    yield


app = FastAPI(lifespan=lifespan)


class Question(BaseModel):
    question: str = Field(min_length=1, max_length=500)


@app.post("/ask")
def ask(request: Question):
    try:
        return app.state.index.answer(request.question)
    except (requests.RequestException, ValueError, KeyError):
        raise HTTPException(503, "Model unavailable")


@app.get("/count")
def count(category: Literal["noise", "waste", "other"]):
    return {"count": count_events(category)}
