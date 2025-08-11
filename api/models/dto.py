from pydantic import BaseModel, Field
from typing import List, Optional, Literal

class TimeWindow(BaseModel):
    start: str  # "HH:MM"
    end: str

class Todo(BaseModel):
    type: Literal["병원", "약국", "기타"] = "병원"
    category: Optional[str] = None  # 진료과 등
    priority: int = 2
    dwell_min: int = 15
    window: Optional[TimeWindow] = None

class Place(BaseModel):
    name: str
    address: Optional[str] = None
    lat: float
    lng: float
    type: Optional[str] = None

class PlanRequest(BaseModel):
    date: str
    transport: Literal["car", "walk", "transit"] = "car"
    start: Place
    end: Optional[Place] = None
    todos: List[Todo] = Field(default_factory=list)
    candidates: List[Place] = Field(default_factory=list)
    lunch: Optional[TimeWindow] = None

class Leg(BaseModel):
    from_idx: int
    to_idx: int
    distance_m: int
    duration_sec: int

class PlanResult(BaseModel):
    ordered_indices: List[int]
    legs: List[Leg]
    total_distance_m: int
    total_duration_sec: int