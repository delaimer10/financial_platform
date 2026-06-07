
from fastapi import FastAPI
from api.assets import router as assets_router
from api.data_sources import router as data_sources_router
from api.data import router as data_router

app = FastAPI(
    title="Financial Data Warehouse API",
    version="1.0.0",
)

app.include_router(assets_router, prefix="/assets", tags=["assets"])
app.include_router(data_sources_router, prefix="/data-sources", tags=["data-sources"])
app.include_router(data_router, prefix="/data", tags=["data"])
