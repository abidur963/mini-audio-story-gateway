
from fastapi import HTTPException, status

from app.repositories.story_repository import story_repository
from app.schemas.story import StoryCreate, StoryUpdate, StoryPatch


class StoryService:
    """
    Handles business logic for story management.
    """

    def __init__(self):
        self.repository = story_repository

    # CREATE
    def create_story(self, story: StoryCreate) -> dict:
        return self.repository.create(story)

    # READ ALL
    def get_all_stories(self) -> list[dict]:
        return self.repository.get_all()

    # READ ONE
    def get_story(self, story_id: int) -> dict:
        story = self.repository.get_by_id(story_id)

        if story is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Story not found"
            )

        return story

    # UPDATE (PUT)
    def update_story(
        self,
        story_id: int,
        story: StoryUpdate
    ) -> dict:

        updated_story = self.repository.update(story_id, story)

        if updated_story is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Story not found"
            )

        return updated_story

    # PARTIAL UPDATE (PATCH)
    def patch_story(
        self,
        story_id: int,
        story: StoryPatch
    ) -> dict:

        updated_story = self.repository.patch(story_id, story)

        if updated_story is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Story not found"
            )

        return updated_story

    # DELETE
    def delete_story(self, story_id: int) -> None:
        deleted = self.repository.delete(story_id)

        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Story not found"
            )


# Shared service instance
story_service = StoryService()
