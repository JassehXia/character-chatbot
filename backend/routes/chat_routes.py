from fastapi import APIRouter, Request
from models.memory_model import save_message, get_memory
from prompts import SYSTEM_PROMPTS
from openai import OpenAI
import os

router = APIRouter()

# OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@router.post("/chat")
async def chat_endpoint(request: Request):
    try:
        data = await request.json()

        # Required data
        user_email = data.get("user_email")
        character = data.get("character", "Default AI")
        message = data.get("message")

        if not user_email or not message:
            return {"error": "Missing user_email or message"}

        # Save user message
        save_message(user_email, character, "user", message)

        # Retrieve previous memory
        memory_messages = get_memory(user_email, character)

        # Prepare messages for OpenAI
        messages = [{"role": m["role"], "content": m["content"]} for m in memory_messages]

        # Add system prompt if exists
        system_prompt = SYSTEM_PROMPTS.get(character)
        if system_prompt:
            messages.insert(0, {"role": "system", "content": system_prompt})

        # Append current user message
        messages.append({"role": "user", "content": message})

        # Generate response from OpenAI
        completion = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages
        )

        reply = completion.choices[0].message.content.strip()

        # Save bot reply
        save_message(user_email, character, "bot", reply)

        return {"reply": reply}

    except Exception as e:
        print("ERROR in chat_endpoint:", e)
        return {"error": str(e)}
