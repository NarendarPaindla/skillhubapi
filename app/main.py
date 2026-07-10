from fastapi import FastAPI
from app.core.config import settings
from contextlib import asynccontextmanager
from app.db.database import (
    connect_to_mongodb,
    close_mongodb_connection,
    database,
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongodb()

    yield

    await close_mongodb_connection()

app=FastAPI(
    title=settings.project_name,
    version=settings.project_version,
    lifespan=lifespan
)




@app.get("/")
async def root():
    return {
        "message":f"welcome to {settings.project_name}",
        "version":settings.project_version,
        "debug":settings.debug,
    }

@app.get("/db-check")
async def db_check():
    collections=await database.list_collection_names()
    return{
        "database":settings.database_name,
        "collections":collections
    }