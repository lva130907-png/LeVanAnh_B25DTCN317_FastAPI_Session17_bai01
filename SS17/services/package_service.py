from sqlalchemy.orm import Session

from models.packages_model import PackageModel
from schemas.package_schema import PackageUpdate


def handle_update_package(package_id: int, payload: PackageUpdate, db: Session):

    package = (
        db.query(PackageModel)
        .filter(PackageModel.id == package_id)
        .first()
    )

    if package is None:
        return None

    update_fields = payload.model_dump(exclude_unset=True)

    try:

        for field, value in update_fields.items():
            setattr(package, field, value)

        db.commit()
        db.refresh(package)

        return package

    except Exception:
        db.rollback()
        raise