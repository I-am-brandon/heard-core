# app/services/items_services.py

from uuid import uuid4, UUID
from datetime import datetime

from app.models.schemas import GiftItemCreate, GiftItem
# from app.db.memory import lists_db, items_db

from uuid import uuid4, UUID
from datetime import datetime

from app.models.schemas import GiftItemCreate, GiftItem
# from app.db.memory import lists_db, items_db

from datetime import datetime, UTC

from sqlalchemy.orm import Session

# from uuid import UUID
from app.db import db_models
from app.models.schemas import GiftListCreate, ListDetail, ListStats



def add_item_to_list(list_id: UUID, payload: GiftItemCreate) -> GiftItem:
    """
    Add a new item to a specific list.
    """
    # ensure the list exists
    if list_id not in lists_db:
        raise ValueError("List not found")

    item_id = uuid4()

    new_item = GiftItem(
        id=item_id,
        list_id=list_id,
        name=payload.name,
        price=payload.price,
        url=payload.url,
        notes=payload.notes,
        purchased=False,
        created_at=datetime.now(UTC),
        # created_at=datetime.utcnow(),
    )

    items_db[item_id] = new_item
    return new_item


def update_item_purchase_status(item_id: UUID, purchased: bool) -> GiftItem:
    """
    Toggle purchased flag on an item.
    """
    item = items_db.get(item_id)
    if item is None:
        raise ValueError("Item not found")

    # copy/update pattern; in real code could just mutate
    updated_item = item.model_copy(update={"purchased": purchased})
    items_db[item_id] = updated_item
    return updated_item
