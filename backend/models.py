from pydantic import BaseModel

class Complaint(BaseModel):
    text: str
    location: str
    category: str = "unknown"
    urgency: str = "low"