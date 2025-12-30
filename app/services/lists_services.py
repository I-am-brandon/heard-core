# app/services/lists_services.py

from uuid import uuid4, UUID
from datetime import datetime, UTC
# from datetime import datetime
from typing import List

from app.models.schemas import GiftListCreate, GiftList, GiftItemCreate, GiftItem, ListDetail, ListStats

# from app.db.memory import lists_db, items_db, get_items_by_list_id
from app.db import db_models


from sqlalchemy.orm import Session
# from uuid import UUID
# from app.db import models
# from app.models.schemas import GiftListCreate, ListDetail, ListStats

# OLD----------------------------------------
# def create_list(payload: GiftListCreate) -> GiftList:
#     list_id = uuid4()
#     # share_id = uuid4()
    
    
#     new_list = GiftList(
#         id=list_id,
#         name=payload.name,
#         owner=payload.owner,
#         share_id=uuid4(),
#         created_at=datetime.now(UTC)
#         # created_at=datetime.datetime.now(datetime.UTC)
#         # created_at=datetime.utcnow()
#     )
    
#     lists_db[new_list.id] = new_list
    # return new_list

# --------00

# OLD
def compute_item_stats(items: GiftItem) -> dict:
    items_count = len(items)
    purchased_count = sum(1 for item in items if item.purchased)
    remaining_items = items_count - purchased_count
    
    total_cost = sum(item.price or 0 for item in items)
    
    return ListStats(
        total_items=items_count,
        purchased_items=purchased_count,
        remaining_items=remaining_items,
        total_estimated_cost=total_cost,
    )
    
    
    # return {
    #     "id": item.id,
    #     "purchased": item.purchased,
    #     "price": item.price or 0,
    # }





# OLD
# def _compute_stats_for_items(items: list[GiftItem]) -> ListStats:
#     """
#     Given a list of items, compute totals and cost.
#     """
#     total_items = len(items)
#     purchased_items = sum(1 for item in items if item.purchased)
#     remaining_items = total_items - purchased_items
#     total_estimated_cost = sum(item.price or 0 for item in items)

#     return ListStats(
#         total_items=total_items,
#         purchased_items=purchased_items,
#         remaining_items=remaining_items,
#         total_estimated_cost=total_estimated_cost,
#     )




def get_list_with_details(list_id: UUID) -> ListDetail:    
    # Owner view: get list + all items + stats by internal list_id.
    # Raise
    gift_list = lists_db.get(list_id)
    if gift_list is None:
        raise ValueError("List not found")
    items = get_items_by_list_id(list_id)
    stats = compute_item_stats(items)
    
    # Return combined detail with that list, its items, and stats as defined in the schemas
    return ListDetail(
        list=gift_list,
        items=items,
        stats=stats,
    )

# def get_list_with_details(list_id: UUID) -> ListDetail:
#     """
#     Owner view: get list + all items + stats by internal list_id.
#     Raise error if not found (HTTP layer will convert to 404).
#     """
#     gift_list = lists_db.get(list_id)
#     if gift_list is None:
#         raise ValueError("List not found")

#     items = get_items_by_list_id(list_id)
#     stats = compute_stats_for_items(items)

#     return ListDetail(
#         list=gift_list,
#         items=items,
#         stats=stats,
#     )


def get_list_by_share_id(share_id: UUID) -> ListDetail:
    """
    Public view: similar to get_list_with_details but lookup by share_id.
    """
    # find list where list.share_id == share_id
    matching_list = None
    for gift_list in lists_db.values():
        if gift_list.share_id == share_id:
            matching_list = gift_list
            break

    if matching_list is None:
        raise ValueError("List not found")

    items = get_items_by_list_id(matching_list.id)
    stats = compute_item_stats(items)

    return ListDetail(
        list=matching_list,
        items=items,
        stats=stats,
    )
    
    
    
    
    # DB INCORPORATOIN 
def create_list_db(db: Session, list_in: GiftListCreate) -> db_models.List:
    db_list = db_models.List(
        name=list_in.name,
        owner=list_in.owner,
        description=list_in.description,
        occasion=list_in.occasion,
        event_date=list_in.event_date,
    )
    db.add(db_list)
    db.commit()
    db.refresh(db_list)
    return db_list


def get_list_db(db: Session, list_id: UUID) -> db_models.List | None:
    return db.query(db_models.List).filter(db_models.List.id == str(list_id)).first()



def get_list_detail_db(db: Session, list_id: UUID) -> ListDetail | None:
    db_list = get_list(db, list_id)
    if not db_list:
        return None

    items = db_list.items  # via relationship

    total_items = len(items)
    purchased_items = sum(1 for i in items if i.purchased)
    remaining_items = total_items - purchased_items
    total_cost = sum(i.price or 0 for i in items)

    stats = ListStats(
        total_items=total_items,
        purchased_items=purchased_items,
        remaining_items=remaining_items,
        total_estimated_cost=total_cost,
    )

    return ListDetail(list=db_list, items=items, stats=stats)

