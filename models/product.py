from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, Float, DateTime
from core.database import Base


def now():
    return datetime.now(timezone.utc).replace(tzinfo=None)


class ProductModel(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    quantity = Column(Integer, default=0)
    max_temperature = Column(Float, nullable=False)
    expiry_date = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=now)
    last_temp = Column(Float)
    alerted = Column(Integer, default=0)
