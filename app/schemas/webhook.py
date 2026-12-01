from pydantic import BaseModel, Field


class NotificationWebhook(BaseModel):
    event: str = Field(min_length=3)
    story_id: int = Field(gt=0)
    message: str = Field(min_length=3)
    external_post_id: int | None = Field(default=None, gt=0)