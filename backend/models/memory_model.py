# backend/models/memory_model.py
from pymongo import MongoClient
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

MONGO_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME", "chatbot_db")
COLLECTION_NAME = "sessions"

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
collection = db[COLLECTION_NAME]  # for general sessions (if needed)
users_collection = db["users"]   # for storing users and character messages


def get_memory(user_email: str, character: str):
    """
    Returns the list of messages for a specific user and character.
    If no messages exist yet, returns an empty list.
    """
    user = users_collection.find_one({"email": user_email})
    if not user:
        return []

    characters = user.get("characters", {})
    return characters.get(character, [])


def save_message(user_email: str, character: str, role: str, content: str):
    """
    Saves a message for a user and character in MongoDB.
    Automatically creates user or character if they don't exist.
    """
    if not user_email or not character or not role or not content:
        raise ValueError("All parameters are required for save_message")

    # Make sure the user exists
    users_collection.update_one(
        {"email": user_email},
        {"$setOnInsert": {"email": user_email, "characters": {}}},
        upsert=True
    )

    # Push the message into the correct character array
    result = users_collection.update_one(
        {"email": user_email},
        {"$push": {f"characters.{character}": {"role": role, "content": content}}}
    )

    return result
