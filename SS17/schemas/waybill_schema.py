from pydantic import BaseModel, ConfigDict


class WaybillBase(BaseModel):
    tracking_number: str
    shipping_status: str
    package_id: int


class WaybillCreate(WaybillBase):
    pass


class WaybillResponse(WaybillBase):
    id: int

    model_config = ConfigDict(from_attributes=True)