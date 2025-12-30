# app/db/models.py

import uuid
from datetime import datetime

from sqlalchemy import (
    Column,
    String,
    DateTime,
    Boolean,
    Float,
    ForeignKey,
)
from sqlalchemy.orm import relationship

from app.db.session import Base


# Definiting the CLASS fields again in the databae as scene in models.schemas plus 
# creating a relationship mapping from the databse entries and schema fields



class List(Base):
    __tablename__ = "lists"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    share_id = Column(String, nullable=False, default=lambda: str(uuid.uuid4()))
    owner = Column(String, nullable=True)
    description = Column(String, nullable=True)
    occasion = Column(String, nullable=True)
    event_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    # Relationship to items
    items = relationship(
        "Item",
        back_populates="list",
        cascade="all, delete-orphan",
    )


class Item(Base):
    __tablename__ = "items"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    list_id = Column(String, ForeignKey("lists.id"), index=True, nullable=False)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=True)
    url = Column(String, nullable=True)
    notes = Column(String, nullable=True)
    purchased = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    list = relationship("List", back_populates="items")
