from fastapi import APIRouter, Depends
from core.database import get_db
from services.auth_service import admin, current_user
from services import logistic_service
from schemas.shipment_schema import ShipmentCreate

router = APIRouter()


@router.post("", status_code=201, dependencies=[Depends(admin)])
def create(data: ShipmentCreate, db=Depends(get_db)):
    return logistic_service.dispatch(db, data)


@router.get("/{shipment_id}", dependencies=[Depends(current_user)])
def tracking(shipment_id: int, db=Depends(get_db)):
    return logistic_service.track(db, shipment_id)


@router.post("/{shipment_id}/deliver", dependencies=[Depends(admin)])
def complete(shipment_id: int, db=Depends(get_db)):
    return logistic_service.deliver(db, shipment_id)
