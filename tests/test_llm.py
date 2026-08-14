from dotenv import load_dotenv
import os
from google import genai
from google.genai import types
from app.prompts import build_user_prompt, SYSTEM_PROMPT
from app.models import EmailAnalysis

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

response = client.models.generate_content(
    model="gemini-3.7-flash",
    contents=build_user_prompt("Please send the email to the client"),
    config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
)
print(response.text)
