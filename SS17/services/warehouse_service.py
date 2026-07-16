from sqlalchemy.orm import Session

from models.warehouses_model import WarehouseModel
from schemas.warehouse_schema import WarehouseCreate


def handle_create_warehouse(payload: WarehouseCreate, db: Session):
    warehouse = WarehouseModel(
        warehouse_name=payload.warehouse_name,
        location=payload.location
    )

    try:
        db.add(warehouse)
        db.commit()
        db.refresh(warehouse)
        return warehouse

    except Exception:
        db.rollback()
        raise


def handle_get_detail_warehouse(warehouse_id: int, db: Session):
    warehouse = (
        db.query(WarehouseModel)
        .filter(WarehouseModel.id == warehouse_id)
        .first()
    )

    return warehouse