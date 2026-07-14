from bson import ObjectId

from app.db.database import database


class UserRepository:

    async def create(
        self,
        user_data: dict
    ):
        return await database.users.insert_one(
            user_data
        )

    async def get_all(
        self
    ):
        return await (
            database.users
            .find()
            .to_list(length=None)
        )

    async def get_by_id(
        self,
        object_id: ObjectId
    ):
        return await database.users.find_one(
            {
                "_id": object_id
            }
        )

    async def get_by_email(
        self,
        email: str
    ):
        return await database.users.find_one(
            {
                "email": email
            }
        )

    async def get_by_username(
        self,
        username: str
    ):
        return await database.users.find_one(
            {
                "username": username
            }
        )

    async def update(
        self,
        object_id: ObjectId,
        data: dict
    ):
        return await database.users.update_one(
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
        return await database.users.delete_one(
            {
                "_id": object_id
            }
        )


user_repository = UserRepository()