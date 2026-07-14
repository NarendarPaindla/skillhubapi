from fastapi import APIRouter
from fastapi import HTTPException
from fastapi import Query
from fastapi import status

from app.schemas.user_schema import (
    UserCreate,
    UserUpdate,
    UserResponse
)

from app.services.user_service import (
    user_service
)

from app.utils.object_id import (
    validate_object_id
)

from app.utils.responses import (
    success_response
)

from app.utils.serializer import (
    user_serializer,
    user_serializer_list
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post(
    "/",
    status_code=status.HTTP_201_CREATED
)
async def create_user(
    user: UserCreate
):
    result = await user_service.create_user(
        user
    )

    return success_response(
        "User Created Successfully",
        {
            "id": str(result.inserted_id)
        }
    )

@router.get("/")
async def get_users():

    users = await user_service.get_users()

    return success_response(
        "Users fetched successfully",
        user_serializer_list(users)
    )

@router.get(
    "/{user_id}"
)
async def get_user(
    user_id: str
):

    object_id = validate_object_id(
        user_id
    )

    if object_id is None:
        raise HTTPException(
            status_code=400,
            detail="Invalid User ID"
        )

    user = await user_service.get_user(
        object_id
    )

    return success_response(
        "User fetched successfully",
        user_serializer(user)
    )

@router.put(
    "/{user_id}"
)
async def update_user(
    user_id: str,
    user: UserUpdate
):

    object_id = validate_object_id(
        user_id
    )

    if object_id is None:
        raise HTTPException(
            status_code=400,
            detail="Invalid User ID"
        )

    updated_user = (
        await user_service.update_user(
            object_id,
            user
        )
    )

    return success_response(
        "User Updated Successfully",
        user_serializer(updated_user)
    )

@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_user(
    user_id: str
):

    object_id = validate_object_id(
        user_id
    )

    if object_id is None:
        raise HTTPException(
            status_code=400,
            detail="Invalid User ID"
        )

    await user_service.delete_user(
        object_id
    )