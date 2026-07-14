from app.repository.skill_repository import skill_repository


class SkillService:

    async def create_skill(self, skill):
        return await skill_repository.create(
            skill.model_dump()
        )

    async def get_all_skills(self, page, limit, query=None):
        query = query or {}
        skip = (page - 1) * limit
        skills = await skill_repository.get_all(query, skip, limit)
        total_records = await skill_repository.count(query)
        total_pages = (total_records + limit - 1) // limit

        return {
            "skills": skills,
            "page": page,
            "limit": limit,
            "total_records": total_records,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_previous": page > 1,
        }

    async def get_skill(self, object_id):
        return await skill_repository.get_by_id(
            object_id
        )

    async def update_skill(
        self,
        object_id,
        skill
    ):
        return await skill_repository.update(
            object_id,
            skill.model_dump()
        )

    async def delete_skill(
        self,
        object_id
    ):
        return await skill_repository.delete(
            object_id
        )


skill_service = SkillService()
