import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from models.dto import PlanRequest, PlanResult, Leg
from services.optimize_google import optimize_order

BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:3000")

app = FastAPI(title="HIRA Route Planner API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*", FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health():
    return {"ok": True}

@app.post("/plan", response_model=PlanResult)
async def plan(req: PlanRequest):
    # pick only candidates; in MVP we assume candidates already chosen by user/LLM
    waypoints = [ {"lat": p.lat, "lng": p.lng} for p in req.candidates ]
    start = {"lat": req.start.lat, "lng": req.start.lng}
    end = {"lat": (req.end.lat if req.end else req.start.lat), "lng": (req.end.lng if req.end else req.start.lng)}

    order, legs_raw, total_d, total_t = await optimize_order(start, waypoints, end)

    # Build legs (fallback: empty legs → fill simple zeros)
    legs: List[Leg] = []
    for i, leg in enumerate(legs_raw):
        legs.append(Leg(from_idx=i, to_idx=i+1, distance_m=leg.get("distance_m",0), duration_sec=leg.get("duration_sec",0)))

    return PlanResult(
        ordered_indices=order,
        legs=legs,
        total_distance_m=total_d,
        total_duration_sec=total_t
    )