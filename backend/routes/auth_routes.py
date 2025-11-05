# backend/routes/auth_routes.py
from fastapi import APIRouter, Depends, Request
from fastapi.responses import RedirectResponse
from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()
MONGO_URI = os.getenv("MONGODB_URI")
DB_NAME = os.getenv("DB_NAME", "chatbot_db")
client = MongoClient(MONGO_URI)
db = client[DB_NAME]
users_collection = db["users"]

# This requires Authlib
from authlib.integrations.starlette_client import OAuth
from starlette.config import Config
from starlette.requests import Request

config = Config(".env")
oauth = OAuth(config)
CONF_URL = 'https://accounts.google.com/.well-known/openid-configuration'
oauth.register(
    name='google',
    server_metadata_url=CONF_URL,
    client_id=os.getenv("GOOGLE_CLIENT_ID"),
    client_secret=os.getenv("GOOGLE_CLIENT_SECRET"),
    client_kwargs={'scope': 'openid email profile'}
)

@router.get("/login")
async def login_via_google(request: Request):
    redirect_uri = "http://localhost:8000/api/auth/callback"
    return await oauth.google.authorize_redirect(request, redirect_uri)

@router.get("/callback")
async def callback(request: Request):
    token = await oauth.google.authorize_access_token(request)
    user_info = await oauth.google.parse_id_token(request, token)
    
    # Upsert user in MongoDB
    users_collection.update_one(
        {"email": user_info["email"]},
        {"$set": {
            "name": user_info.get("name"),
            "picture": user_info.get("picture"),
        }},
        upsert=True
    )
    return {"user": user_info}
