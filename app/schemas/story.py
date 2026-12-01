
from pydantic import BaseModel, Field


# Schema for creating a story
class StoryCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    author: str = Field(min_length=2, max_length=50)
    description: str = Field(min_length=5)
    category: str = Field(min_length=2)
    tags: list[str] = Field(default_factory=list)
    published: bool = False


# Schema for replacing a story (PUT)
class StoryUpdate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    author: str = Field(min_length=2, max_length=50)
    description: str = Field(min_length=5)
    category: str = Field(min_length=2)
    tags: list[str] = Field(default_factory=list)
    published: bool


# Schema for partially updating a story (PATCH)
class StoryPatch(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=100)
    author: str | None = Field(default=None, min_length=2, max_length=50)
    description: str | None = Field(default=None, min_length=5)
    category: str | None = Field(default=None, min_length=2)
    tags: list[str] | None = None
    published: bool | None = None


# Schema for returning a story
class StoryResponse(BaseModel):
    id: int
    title: str
    author: str
    description: str
    category: str
    tags: list[str]
    published: bool
