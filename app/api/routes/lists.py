# app/api/routes/lists.py

from fastapi import APIRouter, Depends, HTTPException
from uuid import UUID
from sqlalchemy.orm import Session

from app.db.session import SessionLocal

from app.models.schemas import (
    GiftListCreate,
    GiftList,
    ListDetail,
)

from app.services import lists_services



router = APIRouter(prefix="/lists", tags=["lists"])



def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# @router.post("", response_model=GiftList, status_code=201)
# def create_list_endpoint(payload: GiftListCreate):
#     """
#     HTTP handler: create a list.
#     """
#     # call service; service can raise ValueError but not likely here
#     new_list = lists_services.create_list(payload)
#     return new_list


@router.post("/", response_model=GiftList, status_code=201)
def create_list(list_in: GiftListCreate, db: Session = Depends(get_db)):
    return lists_services.create_list_db(db, list_in)



# @router.get("/{list_id}", response_model=ListDetail)
# def get_list_details(list_id: UUID):
#     """
#     Owner view: list + items + stats.
#     """
#     try:
#         return lists_services.get_list_with_details(list_id)
#     except ValueError:
#         raise HTTPException(status_code=404, detail="List not found")


@router.get("/{list_id}", response_model=ListDetail)
def get_list_detail(list_id: UUID, db: Session = Depends(get_db)):
    result = lists_services.get_list_detail_db(db, list_id)
    if not result:
        raise HTTPException(status_code=404, detail="List not found")
    return result


@router.get("/public/{share_id}", response_model=ListDetail)
def get_public_list(share_id: UUID):
    """
    Public view: list + items + stats, by share_id.
    """
    try:
        return lists_services.get_list_by_share_id(share_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="List not found")



# @router.get("/{list_id}", response_model=ListDetail)
# def get_list_detail(list_id: UUID, db: Session = Depends(get_db)):
#     result = lists_services.get_list_detail_db(db, list_id)
#     if not result:
#         raise HTTPException(status_code=404, detail="List not found")
#     return result