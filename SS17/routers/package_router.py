from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.package_schema import (
    PackageUpdate,
    PackageResponse,
)
from services import package_service

router = APIRouter(
    prefix="/packages",
    tags=["Packages"]
)


@router.patch(
    "/{package_id}",
    response_model=PackageResponse,
    status_code=status.HTTP_200_OK
)
def update_package(
    package_id: int,
    payload: PackageUpdate,
    db: Session = Depends(get_db)
):
    package = package_service.handle_update_package(
        package_id,
        payload,
        db
    )

    if package is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy kiện hàng"
        )

    return package