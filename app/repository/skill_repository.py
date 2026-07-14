from app.db.database import database


class SkillRepository:

    async def create(self, skill_data: dict):
        return await database.skills.insert_one(skill_data)

    async def get_all(self,query,skip:int,limit:int):
        return await (database.skills
                      .find(query)
                      .skip(skip)
                      .limit(limit)
                      .to_list(length=limit))

    async def get_by_id(self, object_id):
        return await database.skills.find_one(
            {"_id": object_id}
        )

    async def update(self, object_id, data):
        return await database.skills.update_one(
            {"_id": object_id},
            {"$set": data}
        )

    async def delete(self, object_id):
        return await database.skills.delete_one(
            {"_id": object_id}
        )
    async def count(self,query):
        return await database.skills.count_documents(query)
        

skill_repository = SkillRepository()