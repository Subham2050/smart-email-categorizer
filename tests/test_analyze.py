from fastapi.testclient import TestClient
from unittest.mock import patch
from app.main import app
from app.models import EmailAnalysis, EmailCategory, SentimentLevel, UrgencyLevel, ActionItem

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"

@patch("app.llm_service.LLMService.analyze_email")
def test_analyze_email_endpoint(mock_analyze):
    # Setup mock return value
    mock_analyze.return_value = EmailAnalysis(
        category=EmailCategory.MEETING,
        sentiment=SentimentLevel.NEUTRAL,
        urgency=UrgencyLevel.HIGH,
        summary="A request to schedule a follow-up project meeting.",
        action_items=[
            ActionItem(task="Schedule a meeting", assignee="John Doe", deadline="2026-08-20")
        ],
        reply_draft="Hi, I am available to meet. Let's schedule it."
    )

    payload = {"email_body": "Can we schedule a meeting next week to discuss the project status? - John Doe"}
    response = client.post("/analyze", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert data["category"] == "Meeting"
    assert data["urgency"] == "High"
    assert len(data["action_items"]) == 1
    assert data["action_items"][0]["task"] == "Schedule a meeting"
    assert data["action_items"][0]["assignee"] == "John Doe"
