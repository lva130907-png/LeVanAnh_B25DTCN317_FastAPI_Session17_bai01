from sqlalchemy.orm import Session

from models.waybills_model import WaybillModel


def handle_delete_waybill(waybill_id: int, db: Session):

    waybill = (
        db.query(WaybillModel)
        .filter(WaybillModel.id == waybill_id)
        .first()
    )

    if waybill is None:
        return False

    try:
        db.delete(waybill)
        db.commit()
        return True

    except Exception:
        db.rollback()
        raise