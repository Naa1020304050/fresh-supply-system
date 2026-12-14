from fastapi import HTTPException
from models.product import ProductModel as Lot, now
from models.shipment import Shipment
from services.inventory_service import product


def dispatch(db, data):
    product(db, data.product_id)
    changed = db.query(Lot).filter(
        Lot.id == data.product_id, Lot.quantity >= data.quantity,
        Lot.expiry_date > now(), Lot.last_temp.isnot(None), Lot.alerted == 0
    ).update({Lot.quantity: Lot.quantity - data.quantity}, synchronize_session=False)
    if not changed:
        db.rollback()
        raise HTTPException(409, "Check quantity, expiry and temperature clearance")
    shipment = Shipment(**data.model_dump())
    db.add(shipment)
    db.commit()
    db.refresh(shipment)
    return shipment


def track(db, shipment_id):
    shipment = db.get(Shipment, shipment_id)
    if not shipment:
        raise HTTPException(404, "Shipment not found")
    return shipment


def deliver(db, shipment_id):
    shipment = track(db, shipment_id)
    lot = product(db, shipment.product_id)
    if lot.alerted or lot.expiry_date <= now():
        raise HTTPException(409, "Product on hold or expired")
    changed = db.query(Shipment).filter_by(id=shipment_id, status="IN_TRANSIT").update(
        {"status": "DELIVERED", "delivered_at": now()})
    if not changed:
        raise HTTPException(409, "Already delivered")
    db.commit()
    db.refresh(shipment)
    return shipment
