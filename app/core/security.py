from datetime import datetime
from datetime import timezone
from datetime import timedelta
from passlib.context import CryptContext
from app.core.config import settings
from jose import jwt
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def hash_password(password:str):
    return pwd_context.hash(password)

def verify_password(plain_password,hashed_password):
    return pwd_context.verify(plain_password,hashed_password)

def create_access_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(minutes=settings.access_token_expire_minutes)
    to_encode.update(
        {
            "exp":expire
        }
    )

    encoded_jwt=jwt.encode(
        to_encode,
        settings.secret_key,
        algorithm=settings.algorithm

    )
    return encoded_jwt