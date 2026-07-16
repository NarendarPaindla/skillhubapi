import math

from fastapi import HTTPException

from app.repositories.skill_repository import (
    skill_repository
)

from app.repositories.user_repository import (
    user_repository
)

from app.utils.object_id import (
    validate_object_id
)


class SkillService:

    async def create_skill(
        self,
        skill,current_user
    ):
        object_id = current_user["_id"]

        # Check Duplicate Skill
        existing_skill = await (
            skill_repository.get_by_name(
                skill.name
            )
        )

        if existing_skill:
            raise HTTPException(
                status_code=400,
                detail="Skill Already Exists"
            )

        # Convert Request Model → Dictionary
        data = skill.model_dump()

        # Convert user_id string → ObjectId
        data["user_id"] = object_id

        return await skill_repository.create(
            data
        )

    async def get_skill(
        self,
        object_id
    ):
        skill = await skill_repository.get_by_id(
            object_id
        )

        if skill is None:
            raise HTTPException(
                status_code=404,
                detail="Skill Not Found"
            )

        return skill

    async def get_all_skills(
        self,
        page: int,
        limit: int,
        category: str | None,
        level: str | None,
        search: str | None,
        sort: str,
        order: str
    ):
        query = {}

        if category:
            query["category"] = category

        if level:
            query["level"] = level

        if search:
            query["name"] = {
                "$regex": search,
                "$options": "i"
            }

        skip = (page - 1) * limit

        allowed_sort_fields = {
            "name",
            "category",
            "level",
            "experience"
        }

        if sort not in allowed_sort_fields:
            sort = "name"

        sort_order = (
            -1
            if order.lower() == "desc"
            else 1
        )

        skills = await skill_repository.get_all(
            query=query,
            skip=skip,
            limit=limit,
            sort_field=sort,
            sort_order=sort_order
        )

        total_records = await (
            skill_repository.count(query)
        )

        total_pages = (
            math.ceil(total_records / limit)
            if total_records
            else 1
        )

        return {

            "skills": skills,

            "page": page,

            "limit": limit,

            "total_records": total_records,

            "total_pages": total_pages,

            "has_next": page < total_pages,

            "has_previous": page > 1

        }

    async def update_skill(
        self,
        object_id,
        skill
    ):
        user_object_id = validate_object_id(
            skill.user_id
        )

        if user_object_id is None:
            raise HTTPException(
                status_code=400,
                detail="Invalid User ID"
            )

        user = await user_repository.get_by_id(
            user_object_id
        )

        if user is None:
            raise HTTPException(
                status_code=404,
                detail="User Not Found"
            )

        data = skill.model_dump()

        data["user_id"] = user_object_id

        result = await skill_repository.update(
            object_id,
            data
        )

        if result.matched_count == 0:
            raise HTTPException(
                status_code=404,
                detail="Skill Not Found"
            )

        return await skill_repository.get_by_id(
            object_id
        )

    async def delete_skill(
        self,
        object_id
    ):
        result = await skill_repository.delete(
            object_id
        )

        if result.deleted_count == 0:
            raise HTTPException(
                status_code=404,
                detail="Skill Not Found"
            )

    async def get_user_skills(
        self,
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

        user = await user_repository.get_by_id(
            object_id
        )

        if user is None:
            raise HTTPException(
                status_code=404,
                detail="User Not Found"
            )

        return await skill_repository.get_by_user(
            object_id
        )

    async def get_user_skill_count(
        self,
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

        return await skill_repository.count_by_user(
            object_id
        )

    async def get_backend_skills(
        self
    ):
        return await (
            skill_repository.get_backend_skills()
        )

    async def backend_skill_summary(
        self
    ):
        return await (
            skill_repository.backend_skill_summary()
        )

skill_service = SkillService()