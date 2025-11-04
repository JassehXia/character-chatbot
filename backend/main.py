from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import openai
import os

# --- Load environment variables early ---
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")
print("✅ OpenAI API Key loaded:", bool(openai.api_key))

# --- Initialize FastAPI lifespan ---
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 FastAPI server is starting up!")
    yield
    print("🛑 FastAPI server is shutting down!")

app = FastAPI(lifespan=lifespan)

# --- CORS middleware ---
origins = [
    "http://localhost:5173",  # React/Vite frontend
    "http://localhost:3000",  # optional local dev port
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Import and register routes ---
from routes.chat_routes import router as chat_router
app.include_router(chat_router, prefix="/api")

# --- Root endpoint (for testing) ---
@app.get("/")
async def root():
    return {"message": "FastAPI backend running!"}
