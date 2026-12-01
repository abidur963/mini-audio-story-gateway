from fastapi import HTTPException

from app.repositories.story_repository import story_repository
from app.schemas.webhook import NotificationWebhook
from app.services.external_api import external_api_service


class WebhookService:

    async def process_notification(
        self,
        payload: NotificationWebhook
    ) -> dict:

        # Step 1: Check whether the story exists
        story = story_repository.get_by_id(payload.story_id)

        if story is None:
            raise HTTPException(
                status_code=404,
                detail="Story not found"
            )

        # Step 2: Retrieve optional external post
        external_post = None

        if payload.external_post_id is not None:
            external_post = await external_api_service.get_post(
                payload.external_post_id
            )

            if external_post is None:
                raise HTTPException(
                    status_code=502,
                    detail="External API request failed"
                )

        # Step 3: Prepare notification response
        return {
            "status": "success",
            "message": "Notification processed successfully",
            "event": payload.event,
            "story_id": story["id"],
            "story_title": story["title"],
            "notification": payload.message,
            "external_post": external_post
        }


webhook_service = WebhookService()