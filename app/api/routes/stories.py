
from fastapi import APIRouter, status, Response

from app.schemas.story import (
    StoryCreate,
    StoryUpdate,
    StoryPatch,
    StoryResponse
)

from app.services.story_service import story_service


router = APIRouter(
    prefix="/stories",
    tags=["GolpoJolpo - REST API"]
)


# CREATE STORY
@router.post(
    "",
    response_model=StoryResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_new_story(story: StoryCreate):
    return story_service.create_story(story)


# GET ALL STORIES
@router.get(
    "",
    response_model=list[StoryResponse]
)
async def read_all_stories():
    return story_service.get_all_stories()


# GET ONE STORY
@router.get(
    "/{story_id}",
    response_model=StoryResponse
)
async def read_story(story_id: int):
    return story_service.get_story(story_id)


# UPDATE STORY (PUT)
@router.put(
    "/{story_id}",
    response_model=StoryResponse
)
async def replace_story(
    story_id: int,
    story: StoryUpdate
):
    return story_service.update_story(story_id, story)


# PARTIAL UPDATE STORY (PATCH)
@router.patch(
    "/{story_id}",
    response_model=StoryResponse
)
async def partially_update_story(
    story_id: int,
    story: StoryPatch
):
    return story_service.patch_story(story_id, story)


# DELETE STORY
@router.delete(
    "/{story_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def remove_story(story_id: int):
    story_service.delete_story(story_id)

    return Response(status_code=status.HTTP_204_NO_CONTENT)
