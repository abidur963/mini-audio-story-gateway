
from app.schemas.story import StoryCreate, StoryUpdate, StoryPatch


class StoryRepository:
    """
    Manages story data using temporary in-memory storage.
    """

    def __init__(self):
        self.stories: dict[int, dict] = {}

    # CREATE
    def create(self, story: StoryCreate) -> dict:
        story_id = max(self.stories.keys(), default=0) + 1

        new_story = {
            "id": story_id,
            **story.model_dump()
        }

        self.stories[story_id] = new_story

        return new_story

    # READ ALL
    def get_all(self) -> list[dict]:
        return list(self.stories.values())

    # READ ONE
    def get_by_id(self, story_id: int) -> dict | None:
        return self.stories.get(story_id)

    # UPDATE (PUT)
    def update(
        self,
        story_id: int,
        story: StoryUpdate
    ) -> dict | None:

        if story_id not in self.stories:
            return None

        updated_story = {
            "id": story_id,
            **story.model_dump()
        }

        self.stories[story_id] = updated_story

        return updated_story

    # PARTIAL UPDATE (PATCH)
    def patch(
        self,
        story_id: int,
        story: StoryPatch
    ) -> dict | None:

        if story_id not in self.stories:
            return None

        update_data = story.model_dump(exclude_unset=True)

        self.stories[story_id].update(update_data)

        return self.stories[story_id]

    # DELETE
    def delete(self, story_id: int) -> bool:
        if story_id not in self.stories:
            return False

        del self.stories[story_id]

        return True


# One shared repository instance for the application
story_repository = StoryRepository()
