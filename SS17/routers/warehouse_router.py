from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.warehouse_schema import (
    WarehouseCreate,
    WarehouseResponse,
    WarehouseDetailResponse,
)
from services import warehouse_service

router = APIRouter(
    prefix="/warehouses",
    tags=["Warehouses"]
)


@router.post(
    "/",
    response_model=WarehouseResponse,
    status_code=status.HTTP_201_CREATED
)
def create_warehouse(
    payload: WarehouseCreate,
    db: Session = Depends(get_db)
):
    return warehouse_service.handle_create_warehouse(payload, db)


@router.get(
    "/{warehouse_id}",
    response_model=WarehouseDetailResponse
)
def get_detail_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db)
):
    warehouse = warehouse_service.handle_get_detail_warehouse(
        warehouse_id,
        db
    )

    if warehouse is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy nhà kho"
        )

    return warehouse