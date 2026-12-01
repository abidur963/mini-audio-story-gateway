
from fastapi.testclient import TestClient

from app.main import app
from app.repositories.story_repository import story_repository
from app.schemas.story import StoryCreate
from app.services.external_api import external_api_service


client = TestClient(app)


def test_webhook_story_not_found():
    response = client.post(
        "/webhooks/notifications",
        json={
            "event": "story.published",
            "story_id": 999,
            "message": "Testing missing story handling.",
            "external_post_id": 1
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Story not found"


def test_webhook_invalid_request():
    response = client.post(
        "/webhooks/notifications",
        json={
            "story_id": 1
        }
    )

    assert response.status_code == 422


def test_webhook_success(monkeypatch):
    # Create a story for this test
    story = story_repository.create(
        StoryCreate(
            title="Test Story",
            author="Abid",
            description="A test story for webhook testing.",
            category="Adventure",
            tags=["test"],
            published=True
        )
    )

    # Mock the external API response
    async def fake_get_post(post_id: int):
        return {
            "userId": 1,
            "id": post_id,
            "title": "Mock External Post",
            "body": "This is a mocked external post."
        }

    monkeypatch.setattr(
        external_api_service,
        "get_post",
        fake_get_post
    )

    try:
        response = client.post(
            "/webhooks/notifications",
            json={
                "event": "story.published",
                "story_id": story["id"],
                "message": "Your story has been published.",
                "external_post_id": 1
            }
        )

        assert response.status_code == 200

        data = response.json()

        assert data["status"] == "success"
        assert data["story_title"] == "Test Story"
        assert data["event"] == "story.published"
        assert data["external_post"]["title"] == "Mock External Post"

    finally:
        # Clean up the test story
        story_repository.delete(story["id"])
