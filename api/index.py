from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY = "ak_oa1zngj229nazy05u52i4uql"


class Event(BaseModel):
    user: str
    amount: float
    ts: int


class AnalyticsRequest(BaseModel):
    events: List[Event]


@app.post("/analytics")
def analytics(
    data: AnalyticsRequest,
    x_api_key: str = Header(None)
):
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized"
        )

    total_events = len(data.events)

    unique_users = len(
        set(event.user for event in data.events)
    )

    revenue = sum(
        event.amount
        for event in data.events
        if event.amount > 0
    )

    user_totals = {}

    for event in data.events:
        if event.amount > 0:
            user_totals[event.user] = (
                user_totals.get(event.user, 0)
                + event.amount
            )

    top_user = max(
        user_totals,
        key=user_totals.get
    ) if user_totals else ""

    return {
        "email": "23f1000209@ds.study.iitm.ac.in",
        "total_events": total_events,
        "unique_users": unique_users,
        "revenue": revenue,
        "top_user": top_user
    }


@app.get("/")
def home():
    return {
        "message": "Analytics API"
    }