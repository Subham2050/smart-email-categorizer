import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from app.models import EmailAnalysis
from app.prompts import build_user_prompt, SYSTEM_PROMPT

# Load environment variables (useful for running scripts/tests directly)
load_dotenv()

class LLMService:
    def __init__(self):
        api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("API key not found. Please set GOOGLE_API_KEY or GEMINI_API_KEY in the environment or .env file.")
        self.client = genai.Client(api_key=api_key)
        self.model_name = "gemini-3.5-flash-lite"

    def analyze_email(self, email_body: str) -> EmailAnalysis:
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=build_user_prompt(email_body),
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                response_mime_type="application/json",
                response_schema=EmailAnalysis,
            ),
        )
        
        # response.parsed contains the validated Pydantic model
        if response.parsed is None:
            raise ValueError("Failed to parse response from Gemini model.")
            
        return response.parsed
