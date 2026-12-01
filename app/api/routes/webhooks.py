from fastapi import APIRouter

from app.schemas.webhook import NotificationWebhook
from app.services.webhook_service import webhook_service


router = APIRouter(
    prefix="/webhooks",
    tags=["Webhooks"]
)


@router.post("/notifications")
async def receive_notification(
    payload: NotificationWebhook
):
    return await webhook_service.process_notification(payload)