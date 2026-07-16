from fastapi import HTTPException,status
from app.repositories.user_repository import user_repository
from app.core.security import (
    verify_password,
    create_access_token)

class AuthService:
    async def login(self,email:str,password:str):
        user=await user_repository.get_by_email(email)
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email"
               
            )
        if not verify_password(password,user["password"]):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalide password"
            )
        payload={
            "sub":str(user["_id"])
        }
        access_token=create_access_token(payload)

        return {
            "access_token":access_token,
            "token_type":"bearer"
        }

auth_service=AuthService()