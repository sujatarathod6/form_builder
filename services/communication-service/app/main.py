from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Communication Service", version="1.0.0")

class NotificationRequest(BaseModel):
    user_id: int
    type: str
    message: str

@app.get("/health")
def health():
    return {"status": "healthy", "service": "communication-service"}

@app.post("/notify")
def send_notification(request: NotificationRequest):
    print(f"Notification: {request.message} to user {request.user_id}")
    return {"status": "sent", "notification_id": 1}
