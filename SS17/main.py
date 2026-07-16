from fastapi import FastAPI

from database import Base, engine

import models

from routers import (
    warehouse_router,
    package_router,
    waybill_router,
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Supply Chain Management API"
)

app.include_router(warehouse_router)
app.include_router(package_router)
app.include_router(waybill_router)