from uuid import UUID
from app.services import lists_services
from app.models.schemas import GiftListCreate
from app.db import db_models

def test_create_list_service(db_session):
    created = lists_services.create_list_db(
        db_session,
        GiftListCreate(name="Friendsmas", owner="Brandon")
    )

    assert created.id is not None
    UUID(created.id)  # stored as str UUID in DB model
    assert created.name == "Friendsmas"
    assert created.owner == "Brandon"


def test_list_detail_stats_service(db_session):
    # Make a list
    db_list = db_models.List(name="Test", owner="B")
    db_session.add(db_list)
    db_session.commit()
    db_session.refresh(db_list)

    # Add items
    i1 = db_models.Item(list_id=db_list.id, name="A", price=10.0, purchased=False)
    i2 = db_models.Item(list_id=db_list.id, name="B", price=5.0, purchased=True)
    db_session.add_all([i1, i2])
    db_session.commit()

    detail = lists_services.get_list_detail_db(db_session, UUID(db_list.id))
    assert detail is not None
    assert detail.stats.total_items == 2
    assert detail.stats.purchased_items == 1
    assert detail.stats.remaining_items == 1
    assert detail.stats.total_estimated_cost == 15.0
