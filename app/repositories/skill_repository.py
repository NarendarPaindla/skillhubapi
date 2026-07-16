from bson import ObjectId

from app.db.database import database


class SkillRepository:

    async def create(self,data: dict):
        return await database.skills.insert_one(data)

    async def get_all(self,query: dict,skip: int,limit: int,sort_field: str,sort_order: int):
        return await (
            database.skills
            .find(query)
            .sort(sort_field, sort_order)
            .skip(skip)
            .limit(limit)
            .to_list(length=limit)
        )

    async def count(
        self,
        query: dict
    ):
        return await database.skills.count_documents(
            query
        )

    async def get_by_id(
        self,
        object_id: ObjectId
    ):
        return await database.skills.find_one(
            {
                "_id": object_id
            }
        )

    async def get_by_name(
        self,
        name: str
    ):
        return await database.skills.find_one(
            {
                "name": name
            }
        )

    async def get_by_user(
        self,
        object_id: ObjectId
    ):
        return await (
            database.skills
            .find(
                {
                    "user_id": object_id
                }
            )
            .to_list(length=None)
        )

    async def count_by_user(
        self,
        object_id: ObjectId
    ):
        return await database.skills.count_documents(
            {
                "user_id": object_id
            }
        )

    async def update(
        self,
        object_id: ObjectId,
        data: dict
    ):
        return await database.skills.update_one(
            {
                "_id": object_id
            },
            {
                "$set": data
            }
        )

    async def delete(
        self,
        object_id: ObjectId
    ):
        return await database.skills.delete_one(
            {
                "_id": object_id
            }
        )

    # ----------------------------
    # Aggregation APIs
    # ----------------------------

    async def get_backend_skills(
        self
    ):
        cursor = database.skills.aggregate(
            [
                {
                    "$match": {
                        "category": "Backend"
                    }
                }
            ]
        )

        return await cursor.to_list(
            length=None
        )

    async def backend_skill_summary(
        self
    ):
        cursor = database.skills.aggregate(
            [
                {
                    "$match": {
                        "category": "Backend"
                    }
                },
                {
                    "$project": {
                        "_id": 0,
                        "name": 1,
                        "experience": 1
                    }
                }
            ]
        )

        return await cursor.to_list(
            length=None
        )


skill_repository = SkillRepository()