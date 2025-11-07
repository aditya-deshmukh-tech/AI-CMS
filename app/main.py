from beanie import init_beanie
from fastapi import FastAPI
from motor.motor_asyncio import AsyncIOMotorClient
from app.api import health, cms_api
from app.core.logging_config import setup_logging
from app.models.cms_model import CMSContent

setup_logging()

app = FastAPI()

@app.on_event("startup")
async def app_init():
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    await init_beanie(database=client.mydatabase, document_models=[CMSContent])

app.include_router(health.router, prefix="/api")
app.include_router(cms_api.router, prefix="/cms")