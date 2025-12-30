# # app/db/memory.py

# from typing import Dict
# from uuid import UUID
# from app.models.schemas import GiftList, GiftItem


# # lists_db = Dict[UUID, GiftList]
# # # lists_db: Dict[UUID, GiftList] = {}
# # # items_db: Dict[UUID, GiftItem] = {} 

# lists_db = {}
# items_db = {}

# # This works fine — Python won’t break.
# # You just lose types.


# # Helper to query items by list_id
# def get_items_by_list_id(list_id: UUID) -> list[GiftItem]:
#     items = []
#     for item in items_db.values():
#         if item.list_id == list_id:
#             items.append(item)
#     return items
#     # return [item for item in items_db.values() if item.list_id == list_id]