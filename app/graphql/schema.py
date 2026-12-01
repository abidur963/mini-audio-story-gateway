import strawberry

from app.graphql.types import Story
from app.repositories.story_repository import story_repository
from app.schemas.story import StoryCreate


def convert_to_graphql_story(story_data: dict) -> Story:
    return Story(**story_data)


@strawberry.type
class Query:

    @strawberry.field
    def all_stories(self) -> list[Story]:
        stories = story_repository.get_all()

        return [
            convert_to_graphql_story(story)
            for story in stories
        ]

    @strawberry.field
    def get_story(self, id: int) -> Story | None:
        story = story_repository.get_by_id(id)

        if story is None:
            return None

        return convert_to_graphql_story(story)

    @strawberry.field
    def stories_by_category(self, category: str) -> list[Story]:
        stories = story_repository.get_all()

        filtered_stories = [
            story for story in stories
            if story["category"].lower() == category.lower()
        ]

        return [
            convert_to_graphql_story(story)
            for story in filtered_stories
        ]

    @strawberry.field
    def stories_by_tag(self, tag: str) -> list[Story]:
        stories = story_repository.get_all()

        filtered_stories = [
            story for story in stories
            if any(
                existing_tag.lower() == tag.lower()
                for existing_tag in story["tags"]
            )
        ]

        return [
            convert_to_graphql_story(story)
            for story in filtered_stories
        ]


@strawberry.type
class Mutation:

    @strawberry.mutation
    def add_story(
        self,
        title: str,
        author: str,
        description: str,
        category: str,
        tags: list[str],
        published: bool = False
    ) -> Story:

        validated_story = StoryCreate(
            title=title,
            author=author,
            description=description,
            category=category,
            tags=tags,
            published=published
        )

        new_story = story_repository.create(validated_story)

        return convert_to_graphql_story(new_story)


schema = strawberry.Schema(
    query=Query,
    mutation=Mutation
)