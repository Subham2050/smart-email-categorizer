import os
from fastapi import FastAPI, HTTPException, status
from dotenv import load_dotenv
from app.models import EmailRequest, EmailAnalysis
from app.llm_service import LLMService

# Load environment variables from .env
load_dotenv()

app = FastAPI(
    title="Smart Email Categorizer & Action Extractor",
    description="An AI-powered service to analyze emails and extract structured information.",
    version="1.0.0"
)

# Initialize the LLM service
try:
    llm_service = LLMService()
except Exception as e:
    # We log/print the error but don't crash startup if key is missing during build time
    print(f"Warning: Failed to initialize LLMService: {e}")
    llm_service = None

@app.get("/")
def read_root():
    return {
        "status": "online",
        "message": "Welcome to the Smart Email Categorizer & Action Extractor API. Go to /docs for Swagger UI."
    }

@app.post("/analyze", response_model=EmailAnalysis, status_code=status.HTTP_200_OK)
def analyze_email(request: EmailRequest):
    global llm_service
    if not llm_service:
        # Try to reinitialize in case env was updated after startup
        try:
            llm_service = LLMService()
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"LLM Service is not available. Please check environment variables. Error: {str(e)}"
            )
            
    try:
        analysis = llm_service.analyze_email(request.email_body)
        return analysis
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while analyzing the email: {str(e)}"
        )
