from fastapi import APIRouter
from app.core.config import settings
from app.schemas.auth_schema import LoginRequest
from app.services.auth_service import auth_service
router=APIRouter(prefix=f"{settings.api_prefix}/auth",tags=["Authentication"])

@router.post("/login")
async def login(credentials:LoginRequest):
    token=await auth_service.login(
        credentials.email,
        credentials.password
    )
    return token
