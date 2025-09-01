from typing import Dict, Optional
from pydantic import BaseModel, Field


class NotificationRequest(BaseModel):
    user: str = Field(..., description="User identifier such as email or phone number")
    message: str = Field(..., description="Notification message body")
    channel: str = Field(..., description="Notification channel: console | email | sms")
    metadata: Optional[Dict[str, str]] = Field(
        default=None, description="Optional metadata for the notification"
    )


class HealthResponse(BaseModel):
    status: str 