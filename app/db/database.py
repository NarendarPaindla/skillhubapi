from motor.motor_asyncio import AsyncIOMotorClient

from app.core.config import settings

client = AsyncIOMotorClient(settings.mongodb_url)

database = client[settings.database_name]


async def connect_to_mongodb():
    await client.admin.command("ping")
    print("✅ Connected to MongoDB")


async def close_mongodb_connection():
    client.close()
    print("❌ MongoDB Connection Closed")