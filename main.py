from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Initialize OpenAI client with your API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

# CORS config to allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PlanRequest(BaseModel):
    city: str
    days: int

@app.post("/plan")
async def generate_plan(req: PlanRequest):
    prompt = (
        f"Plan a {req.days}-day travel itinerary for a visitor to {req.city} inside the United States. "
        f"Include top attractions, food, and suggested activities. Be concise and organized by day."
    )

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful travel planner."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=800
        )
        plan_text = response.choices[0].message.content
        return {"plan": plan_text}
    except Exception as e:
        return {"plan": f"Error generating plan: {str(e)}"}