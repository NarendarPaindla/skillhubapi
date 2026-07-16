from typing import Annotated

from fastapi import APIRouter
from fastapi import HTTPException
from fastapi import Query
from fastapi import status

from app.core.config import settings

from app.schemas.skill_schema import (
    SkillCreate,
    SkillUpdate
)

from app.services.skill_service import (
    skill_service
)

from app.utils.object_id import (
    validate_object_id
)

from app.utils.responses import (
    success_response
)

from app.utils.pagination import (
    paginated_response
)

from app.utils.serializer import (
    skill_serializer,
    skill_serializer_list
)
from fastapi import Depends

from app.dependencies.auth import (
    get_current_user
)
router = APIRouter(
    prefix=f"{settings.api_prefix}/skills",
    tags=["Skills"]
)

@router.post(
    "/",
    status_code=status.HTTP_201_CREATED
)
async def create_skill(
    skill: SkillCreate,
       current_user=Depends(
        get_current_user
    )
):

    result = await skill_service.create_skill(
        skill,current_user
    )

    return success_response(
        "Skill Created Successfully",
        {
            "id": str(result.inserted_id)
        }
    )

@router.get("/")
async def get_skills(

    page: Annotated[
        int,
        Query(ge=1)
    ] = 1,

    limit: Annotated[
        int,
        Query(
            ge=1,
            le=100
        )
    ] = 10,

    category: str | None = None,

    level: str | None = None,

    search: str | None = None,

    sort: str = "name",

    order: str = "asc"

):

    result = await skill_service.get_all_skills(

        page=page,

        limit=limit,

        category=category,

        level=level,

        search=search,

        sort=sort,

        order=order

    )

    return paginated_response(

        message="Skills fetched successfully",

        data=skill_serializer_list(
            result["skills"]
        ),

        page=result["page"],

        limit=result["limit"],

        total_records=result["total_records"],

        total_pages=result["total_pages"],

        has_next=result["has_next"],

        has_previous=result["has_previous"]

    )

@router.get("/{skill_id}")
async def get_skill(
    skill_id: str
):

    object_id = validate_object_id(
        skill_id
    )

    if object_id is None:
        raise HTTPException(
            status_code=400,
            detail="Invalid Skill ID"
        )

    skill = await skill_service.get_skill(
        object_id
    )

    return success_response(
        "Skill fetched successfully",
        skill_serializer(skill)
    )

@router.put("/{skill_id}")
async def update_skill(
    skill_id: str,
    skill: SkillUpdate
):

    object_id = validate_object_id(
        skill_id
    )

    if object_id is None:
        raise HTTPException(
            status_code=400,
            detail="Invalid Skill ID"
        )

    updated_skill = await skill_service.update_skill(
        object_id,
        skill
    )

    return success_response(
        "Skill Updated Successfully",
        skill_serializer(updated_skill)
    )

@router.delete(
    "/{skill_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_skill(
    skill_id: str
):

    object_id = validate_object_id(
        skill_id
    )

    if object_id is None:
        raise HTTPException(
            status_code=400,
            detail="Invalid Skill ID"
        )

    await skill_service.delete_skill(
        object_id
    )

@router.get("/user/{user_id}")
async def get_user_skills(
    user_id: str
):

    skills = await skill_service.get_user_skills(
        user_id
    )

    return success_response(
        "User Skills fetched successfully",
        skill_serializer_list(skills)
    )

@router.get("/user/{user_id}/count")
async def get_user_skill_count(
    user_id: str
):

    total = await skill_service.get_user_skill_count(
        user_id
    )

    return success_response(
        "Skill count fetched successfully",
        {
            "user_id": user_id,
            "total_skills": total
        }
    )

@router.get("/category/backend")
async def backend_skills():

    skills = await skill_service.get_backend_skills()

    return success_response(
        "Backend Skills",
        skill_serializer_list(skills)
    )

@router.get("/category/backend/summary")
async def backend_summary():

    data = await skill_service.backend_skill_summary()

    return success_response(
        "Backend Skill Summary",
        data
    )

@router.get("/me")
async def my_skills(

    current_user=Depends(
        get_current_user
    )

):

    skills = await skill_service.get_user_skills(
        str(current_user["_id"])
    )

    return success_response(
        "My Skills",
        skill_serializer_list(skills)
    )