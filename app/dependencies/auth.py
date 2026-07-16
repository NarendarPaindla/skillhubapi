from bson import ObjectId

from fastapi import Depends
from fastapi import HTTPException

from fastapi.security import (
    OAuth2PasswordBearer
)

from jose import JWTError
from jose import jwt

from app.core.config import settings
from app.db.database import database


oauth2_scheme = OAuth2PasswordBearer(

    tokenUrl="/api/v1/auth/login"

)


async def get_current_user(

    token: str = Depends(
        oauth2_scheme
    )

):

    try:

        payload = jwt.decode(

            token,

            settings.secret_key,

            algorithms=[
                settings.algorithm
            ]

        )

        user_id = payload.get(
            "sub"
        )

        if user_id is None:

            raise HTTPException(

                status_code=401,

                detail="Invalid Token"

            )

        user = await database.users.find_one(

            {

                "_id": ObjectId(
                    user_id
                )

            }

        )

        if user is None:

            raise HTTPException(

                status_code=401,

                detail="User Not Found"

            )

        return user

    except JWTError:

        raise HTTPException(

            status_code=401,

            detail="Invalid Token"

        )