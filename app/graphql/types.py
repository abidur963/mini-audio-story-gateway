import strawberry


@strawberry.type
class Story:
    id: int
    title: str
    author: str
    description: str
    category: str
    tags: list[str]
    published: bool