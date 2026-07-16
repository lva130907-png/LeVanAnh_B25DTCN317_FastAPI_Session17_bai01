from pydantic import BaseModel, ConfigDict


class PackageBase(BaseModel):
    package_code: str
    weight: float
    warehouse_id: int


class PackageCreate(PackageBase):
    pass


class PackageUpdate(BaseModel):
    package_code: str | None = None
    weight: float | None = None
    warehouse_id: int | None = None


class PackageResponse(PackageBase):
    id: int

    model_config = ConfigDict(from_attributes=True)