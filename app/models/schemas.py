# app/models/schemas.py

from pydantic import BaseModel
from typing import Optional, List
from uuid import UUID
from datetime import datetime

# ---------- List schemas ----------
class GiftListCreate(BaseModel):
    name: str
    owner: Optional[str] = None
    
    description: Optional[str] = None
    occasion: Optional[str] = None
    event_date: Optional[datetime] = None
    
class GiftList(BaseModel):
    id : UUID
    name: str
    share_id: UUID
    owner: Optional[str] = None
    created_at: datetime
    
    
# ---------- Gift Item schemas ---------- 

class GiftItemCreate(BaseModel):
    name: str
    price: Optional[float] = None
    url: Optional[str] = None     # keep flexible in MVP
    notes: Optional[str] = None


class GiftItem(BaseModel):
    id: UUID
    list_id: UUID
    name: str
    price: Optional[float] = None
    url: Optional[str] = None
    notes: Optional[str] = None
    purchased: bool
    created_at: datetime


# ---------- Combined / response schemas ----------

class ListStats(BaseModel):
    total_items: int
    purchased_items: int
    remaining_items: int
    total_estimated_cost: float


class ListDetail(BaseModel):
    list: GiftList
    items: List[GiftItem]
    stats: ListStats