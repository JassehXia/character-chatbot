# backend/models/memory_model.py
from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME", "chatbot_db")
COLLECTION_NAME = "sessions"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]


def get_memory(character: str):
    """Retrieve chat history for a given character."""
    return collection.find_one({"character": character})


def save_message(character: str, role: str, content: str):
    """Save a message to a character's chat history."""
    result = collection.update_one(
        {"character": character},
        {"$push": {"messages": {"role": role, "content": content}}},
        upsert=True
    )
    return result
