from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class EmailCategory(str, Enum):
    COMPLAINT = "Complaint"
    MEETING = "Meeting"
    INQUIRY = "Inquiry"
    FOLLOW_UP = "Follow_up"
    FEEDBACK = "Feedback"
    OTHER = "Other"

class SentimentLevel(str, Enum):
    POSITIVE = "Positive"
    NEGATIVE = "Negative"
    NEUTRAL = "Neutral"
    
class UrgencyLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

class EmailRequest(BaseModel):
    email_body:str=Field(description="The raw email text to analyze")

class ActionItem(BaseModel):
    task:str=Field(description="A specific action item or task extracted from the email")
    assignee:Optional[str]=Field(default=None, description="Person responsible, if mentioned")
    deadline:Optional[str]=Field(default=None, description="Due date if mentioned, in YYYY-MM-DD format")

class EmailAnalysis(BaseModel):
    category:EmailCategory=Field(description="The primary category of the email")
    sentiment:SentimentLevel=Field(description="Overall emotional tone of the email")
    urgency:UrgencyLevel=Field(description="How urgently the email needs attention")
    summary:str=Field(description="A brief 1-2 sentence summary of the email")
    action_items:list[ActionItem]=Field(description="List of action items found in the email")
    reply_draft:str=Field(description="A professional auto-drafted reply to the email")