from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from core.database import Base
from models.product import now


class Shipment(Base):
    __tablename__ = "shipments"
    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    destination = Column(String, nullable=False)
    status = Column(String, default="IN_TRANSIT")
    shipped_at = Column(DateTime, default=now)
    delivered_at = Column(DateTime)
