# app/api/routes/items.py

from fastapi import APIRouter, HTTPException
from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import SessionLocal

from app.models.schemas import GiftItemCreate, GiftItem
from app.services import items_services

router = APIRouter(prefix="/items", tags=["items"])


# router = APIRouter(prefix="/lists", tags=["lists"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
        
@router.post("/lists/{list_id}", response_model=GiftItem, status_code=201)
def add_item(list_id: UUID, payload: GiftItemCreate):
    """
    Add an item to a list.
    """
    try:
        return items_services.add_item_to_list(list_id, payload)
    except ValueError as e:
        if "List not found" in str(e):
            raise HTTPException(status_code=404, detail="List not found")
        raise


@router.patch("/{item_id}/purchase", response_model=GiftItem)
def toggle_purchase(item_id: UUID, purchased: bool):
    """
    Toggle purchased flag on an item.
    Body could be a small schema; keeping simple here.
    """
    try:
        return items_services.update_item_purchase_status(item_id, purchased)
    except ValueError:
        raise HTTPException(status_code=404, detail="Item not found")
