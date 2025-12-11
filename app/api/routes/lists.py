# app/api/routes/lists.py

from fastapi import APIRouter, HTTPException
from uuid import UUID

from app.models.schemas import (
    GiftListCreate,
    GiftList,
    ListDetail,
)
from app.services import lists_services

router = APIRouter(prefix="/lists", tags=["lists"])


@router.post("", response_model=GiftList, status_code=201)
def create_list_endpoint(payload: GiftListCreate):
    """
    HTTP handler: create a list.
    """
    # call service; service can raise ValueError but not likely here
    new_list = lists_services.create_list(payload)
    return new_list


@router.get("/{list_id}", response_model=ListDetail)
def get_list_details(list_id: UUID):
    """
    Owner view: list + items + stats.
    """
    try:
        return lists_services.get_list_with_details(list_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="List not found")


@router.get("/public/{share_id}", response_model=ListDetail)
def get_public_list(share_id: UUID):
    """
    Public view: list + items + stats, by share_id.
    """
    try:
        return lists_services.get_list_by_share_id(share_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="List not found")
