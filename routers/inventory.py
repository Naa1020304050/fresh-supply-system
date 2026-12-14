from fastapi import APIRouter, Depends, Query
from core.database import get_db
from models.product import ProductModel
from schemas.product_schema import ProductCreate
from services.auth_service import admin, current_user
from services.inventory_service import InventoryService

router = APIRouter()


@router.post("/products", status_code=201, dependencies=[Depends(admin)])
def receive(data: ProductCreate, db=Depends(get_db)):
    return InventoryService.register_product(db, data)


@router.get("/products", dependencies=[Depends(current_user)])
def products(db=Depends(get_db)):
    return db.query(ProductModel).all()


@router.post("/products/{product_id}/audit", dependencies=[Depends(admin)])
def audit(product_id: int, current_temp: float = Query(allow_inf_nan=False), db=Depends(get_db)):
    return InventoryService.audit_storage_conditions(db, product_id, current_temp)


@router.get("/spoilage", dependencies=[Depends(current_user)])
def spoilage(db=Depends(get_db)):
    return InventoryService.report(db)
