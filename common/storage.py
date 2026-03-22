# common/storage.py
import motor.motor_asyncio
from config import MONGODB_URI, DB_NAME, COLLECTION_NAME

client = motor.motor_asyncio.AsyncIOMotorClient(MONGODB_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]

async def save_doctor(data: dict):
    await collection.update_one(
        {"doctor_id": data.get("doctor_id")},
        {"$set": data},
        upsert=True
    )