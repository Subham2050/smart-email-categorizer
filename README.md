# Smart Email Categorizer & Action Extractor

An AI-powered microservice that analyzes emails and returns structured JSON with:
- **Category** (complaint, meeting, inquiry, etc.)
- **Sentiment** (positive, negative, neutral)
- **Urgency** level
- **Action items** extracted from the email
- **Auto-drafted reply**

## Tech Stack
- **Python 3.10+** — the language
- **FastAPI** — web framework for the API
- **Pydantic** — data validation & JSON schema generation
- **Google Gemini** — LLM for email analysis
- **Uvicorn** — ASGI server to run FastAPI

## Quick Start

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate it (Windows)
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set your API key
# Edit .env and add your Google AI Studio API key
# Example: GOOGLE_API_KEY=[GCP_API_KEY]

# 5. Run the server
uvicorn app.main:app --reload

# 6. Open browser to http://localhost:8000/docs
```

## Project Structure
```
smart-email-categorizer/
├── app/
│   ├── __init__.py        # Makes 'app' a Python package
│   ├── main.py            # FastAPI app & endpoints
│   ├── models.py          # Pydantic data schemas
│   ├── llm_service.py     # LLM integration logic
│   └── prompts.py         # Prompt templates
├── tests/
│   ├── __init__.py
│   └── test_analyze.py
├── requirements.txt
└── README.md
```
