from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from services import waybill_service

router = APIRouter(
    prefix="/waybills",
    tags=["Waybills"]
)


@router.delete(
    "/{waybill_id}",
    status_code=status.HTTP_200_OK
)
def delete_waybill(
    waybill_id: int,
    db: Session = Depends(get_db)
):
    deleted = waybill_service.handle_delete_waybill(
        waybill_id,
        db
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy vận đơn"
        )

    return {
        "message": "Xóa vận đơn thành công"
    }