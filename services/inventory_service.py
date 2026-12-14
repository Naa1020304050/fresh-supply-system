from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from models.product import ProductModel, now


def product(db, product_id):
    item = db.get(ProductModel, product_id)
    if not item:
        raise HTTPException(404, "Product not found")
    return item


class InventoryService:
    @staticmethod
    def register_product(db, product_data):
        item = ProductModel(**product_data.model_dump())
        db.add(item)
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            raise HTTPException(400, "SKU already registered")
        db.refresh(item)
        return item

    @staticmethod
    def audit_storage_conditions(db, product_id, current_temp):
        item = product(db, product_id)
        item.last_temp = current_temp
        alert = current_temp > item.max_temperature
        if alert:
            item.alerted = 1
        result = {"status": "ALERT" if alert else "NORMAL",
                  "message": "Temperature limit exceeded" if alert else "Within limit",
                  "current_temp": current_temp, "max_allowed": item.max_temperature,
                  "on_hold": bool(item.alerted)}
        db.commit()
        return result

    @staticmethod
    def report(db):
        cutoff = now()
        rows = []
        for item in db.query(ProductModel).filter(
                (ProductModel.expiry_date <= cutoff) | (ProductModel.alerted == 1)):
            rows.append({"sku": item.sku, "quantity": item.quantity,
                         "expired": item.expiry_date <= cutoff,
                         "temperature_alert": bool(item.alerted)})
        return {"count": len(rows), "items": rows}
