from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

from .models import NotificationRequest, HealthResponse
from .services import NotificationService, NotificationChannel

app = FastAPI(title="Notification Service", version="0.1.0")

notification_service = NotificationService()


@app.get("/health", response_model=HealthResponse)
async def health() -> HealthResponse:
    return HealthResponse(status="ok")


@app.post("/notify")
async def notify(request: NotificationRequest):
    try:
        channel = NotificationChannel(request.channel)
    except ValueError:
        raise HTTPException(status_code=400, detail=f"Unsupported channel: {request.channel}")

    try:
        notification_service.send_notification(
            user_identifier=request.user,
            message=request.message,
            channel=channel,
            metadata=request.metadata or {},
        )
        return JSONResponse(status_code=202, content={"status": "accepted"})
    except Exception as exc:  # pragma: no cover - placeholder for future error handling
        raise HTTPException(status_code=500, detail=str(exc)) 