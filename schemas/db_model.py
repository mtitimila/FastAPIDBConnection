import datetime

from sqlalchemy import Column, Integer, String, TEXT, DATE, Float

from config.database import Base


class Item(Base):
    __tablename__ = "tbl_items"
    id = Column(Integer, primary_key=True)
    item_name = Column(String(255), nullable=False)
    item_description = Column(TEXT(1500), nullable=False)
    item_price = Column(Float, nullable=False)
    item_created_at = Column(DATE, default=datetime.datetime.now)
