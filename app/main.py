from fastapi import FastAPI,HTTPException
from app.core.config import settings
from contextlib import asynccontextmanager
from app.db.database import (
    connect_to_mongodb,
    close_mongodb_connection,
    database,
)

from app.api.skills import router as skill_router
from app.exceptions.handlers import (http_exception_handler)
from app.api.users import router as user_router
from app.api.auth import router as auth_router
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
app.add_exception_handler(HTTPException,http_exception_handler)

app.include_router(skill_router)
app.include_router(user_router)
app.include_router(auth_router)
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