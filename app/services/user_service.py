from fastapi import HTTPException

from app.core.security import (
    hash_password
)
from app.repositories.user_repository import (
    user_repository
)


class UserService:

    async def create_user(
        self,
        user
    ):
        existing_email = await (
            user_repository.get_by_email(
                user.email
            )
        )

        if existing_email:
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

        existing_username = await (
            user_repository.get_by_username(
                user.username
            )
        )

        if existing_username:
            raise HTTPException(
                status_code=400,
                detail="Username already exists"
            )

        data = user.model_dump()

        data["password"] = hash_password(user.password)

        return await user_repository.create(data)

    async def get_users(self):
        return await user_repository.get_all()

    async def get_user(
        self,
        object_id
    ):
        user = await (
            user_repository.get_by_id(
                object_id
            )
        )

        if user is None:
            raise HTTPException(
                status_code=404,
                detail="User Not Found"
            )

        return user

    async def update_user(
        self,
        object_id,
        user
    ):
        result = await user_repository.update(
            object_id,
            user.model_dump()
        )

        if result.matched_count == 0:
            raise HTTPException(
                status_code=404,
                detail="User Not Found"
            )

        return await user_repository.get_by_id(
            object_id
        )

    async def delete_user(
        self,
        object_id
    ):
        result = await user_repository.delete(
            object_id
        )

        if result.deleted_count == 0:
            raise HTTPException(
                status_code=404,
                detail="User Not Found"
            )


user_service = UserService()