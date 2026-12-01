# Mini Audio-Story & Notification Gateway

An integrated FastAPI backend that combines a story-management REST API,
a Strawberry GraphQL API, webhook notification processing, and an
asynchronous external API client.

> **Integration note:** The webhook endpoint in this project simulates
> an incoming notification workflow. The external API client currently
> uses JSONPlaceholder for demonstration and reverse-API practice. This
> repository does **not** claim to have a live production connection to
> Exoumic.

## Features

-   REST API for creating, reading, updating, partially updating, and
    deleting stories.
-   GraphQL queries for all stories, a story by ID, stories by category,
    and stories by tag.
-   GraphQL mutation for adding a story.
-   Shared in-memory story repository used by both REST and GraphQL.
-   Webhook endpoint for processing `story.published`-style notification
    events.
-   Optional asynchronous request to JSONPlaceholder for an external
    post.
-   Pydantic request validation and FastAPI-generated OpenAPI
    documentation.
-   Automated webhook tests with `pytest`.

## Technology Stack

-   Python 3.14
-   FastAPI
-   Pydantic and pydantic-settings
-   Strawberry GraphQL
-   HTTPX (async HTTP client)
-   Uvicorn
-   pytest

## Project Structure

``` text
mini-audio-story-gateway/
├── .gitignore
├── README.md
├── requirements.txt
├── app/
│   ├── main.py
│   ├── api/
│   │   └── routes/
│   │       ├── stories.py
│   │       └── webhooks.py
│   ├── core/
│   │   └── config.py
│   ├── repositories/
│   │   └── story_repository.py
│   ├── schemas/
│   │   ├── story.py
│   │   └── webhook.py
│   ├── services/
│   │   ├── external_api.py
│   │   ├── story_service.py
│   │   └── webhook_service.py
│   └── graphql/
│       ├── __init__.py
│       ├── types.py
│       ├── schema.py
│       └── router.py
└── tests/
    └── test_webhooks.py
```

## Requirements

-   Python 3.14 (or a compatible modern Python version)
-   Git
-   Internet access for the JSONPlaceholder integration test/manual
    request

## Installation

### 1. Clone the repository

``` bash
git clone https://github.com/abidur963/mini-audio-story-gateway.git
cd mini-audio-story-gateway
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

``` powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, you can run the environment's
Python executable directly:

``` powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Install dependencies

``` bash
python -m pip install -r requirements.txt
```

## Configuration

The application reads optional settings from environment variables or a
local `.env` file.

  ------------------------------------------------------------------------------------------
  Variable                  Default                                  Description
  ------------------------- ---------------------------------------- -----------------------
  `EXTERNAL_API_BASE_URL`   `https://jsonplaceholder.typicode.com`   Base URL for the
                                                                     demonstration external
                                                                     API

  `EXTERNAL_API_TIMEOUT`    `15.0`                                   HTTP request timeout in
                                                                     seconds
  ------------------------------------------------------------------------------------------

Optional `.env` example:

``` env
EXTERNAL_API_BASE_URL=https://jsonplaceholder.typicode.com
EXTERNAL_API_TIMEOUT=15.0
```

Keep `.env` private. It is excluded by `.gitignore`; do not commit real
credentials or private tokens. The current JSONPlaceholder example does
not require an API key.

## Run the Application

From the project root, with the virtual environment active:

``` bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The local application is available at:

-   Home: http://127.0.0.1:8000/
-   Health check: http://127.0.0.1:8000/health
-   Swagger UI: http://127.0.0.1:8000/docs
-   ReDoc: http://127.0.0.1:8000/redoc
-   GraphQL: http://127.0.0.1:8000/graphql

These are local development URLs, not a publicly hosted live demo.

## REST API

The REST API manages stories.

  Method     Endpoint                Purpose                    Typical success status
  ---------- ----------------------- -------------------------- ------------------------
  `POST`     `/stories`              Create a story             `201`
  `GET`      `/stories`              List all stories           `200`
  `GET`      `/stories/{story_id}`   Retrieve one story         `200`
  `PUT`      `/stories/{story_id}`   Replace a story            `200`
  `PATCH`    `/stories/{story_id}`   Partially update a story   `200`
  `DELETE`   `/stories/{story_id}`   Delete a story             `204`

### Example: Create a story

`POST /stories`

``` json
{
  "title": "The Hidden Island",
  "author": "Abid",
  "description": "An adventure on a mysterious island.",
  "category": "Adventure",
  "tags": ["island", "mystery"],
  "published": true
}
```

Use the Swagger UI at `/docs` to try each endpoint and inspect
request/response schemas.

## GraphQL API

Open http://127.0.0.1:8000/graphql.

### Query all stories

``` graphql
query {
  allStories {
    id
    title
    author
    category
    tags
    published
  }
}
```

### Query one story by ID

``` graphql
query {
  getStory(id: 1) {
    id
    title
    author
    description
    category
    tags
    published
  }
}
```

### Filter stories by category

``` graphql
query {
  storiesByCategory(category: "Adventure") {
    id
    title
    category
  }
}
```

### Filter stories by tag

``` graphql
query {
  storiesByTag(tag: "mystery") {
    id
    title
    tags
  }
}
```

### Add a story

``` graphql
mutation {
  addStory(
    title: "Secret Garden"
    author: "Abid"
    description: "A story about a hidden garden."
    category: "Fantasy"
    tags: ["garden", "secret"]
    published: true
  ) {
    id
    title
    author
    category
  }
}
```

The REST and GraphQL APIs use the same in-memory repository, so stories
created through one interface are visible through the other while the
application is running.

## Webhook Notification API

The webhook endpoint accepts a notification payload and processes it
against the local story repository.

`POST /webhooks/notifications`

### Example request

``` json
{
  "event": "story.published",
  "story_id": 1,
  "message": "Your story has been published.",
  "external_post_id": 1
}
```

`external_post_id` is optional. When supplied, the service requests the
matching post from JSONPlaceholder using HTTPX.

### Example successful response

``` json
{
  "status": "success",
  "message": "Notification processed successfully",
  "event": "story.published",
  "story_id": 1,
  "story_title": "The Hidden Island",
  "notification": "Your story has been published.",
  "external_post": {
    "userId": 1,
    "id": 1,
    "title": "Example external post title",
    "body": "Example external post body"
  }
}
```

The external post fields above are illustrative; the actual values are
returned by JSONPlaceholder.

### Relevant response statuses

-   `200`: notification processed successfully.
-   `404`: the requested story does not exist.
-   `422`: the request body failed validation.
-   `502`: the external API request could not be completed successfully.

## External API Integration

The `ExternalAPIService` uses `httpx.AsyncClient` to retrieve a post
from:

``` text
GET https://jsonplaceholder.typicode.com/posts/{post_id}
```

This demonstrates an asynchronous outbound API request, timeout
configuration, and handling of HTTP/network errors.

**Scope limitation:** JSONPlaceholder is a public test API used for this
demonstration. The webhook route is a locally implemented simulation; it
is not evidence of a live Exoumic webhook subscription or production
integration. A real Exoumic integration would require its official
endpoint/event contract, authentication method, signature verification
requirements, and approved credentials to be configured securely.

## Run Tests

Install the project dependencies, then run:

``` bash
python -m pytest -v
```

The webhook test suite covers:

-   Successful notification processing (with the external API call
    mocked).
-   Missing story handling (`404`).
-   Invalid webhook payload handling (`422`).

Latest recorded test result during development: **3 passed**. Run the
test command again after making changes to confirm the current result.

## Current Limitations

-   Story data is stored in memory and is reset when the application
    process restarts.
-   JSONPlaceholder is a demonstration external API, not a production
    Exoumic service.
-   The webhook endpoint demonstrates local event processing; production
    webhook security and provider-specific verification are not
    implemented.
-   The application has been tested locally; no public deployment URL is
    provided.

## Possible Future Improvements

-   Replace in-memory storage with a relational database.
-   Add authentication and role-based authorization.
-   Add provider-specific webhook signature verification and replay
    protection.
-   Integrate the official Exoumic API after its documentation and event
    contract are available.
-   Add deployment configuration, structured logging, and broader
    automated tests.

## Author

**Abidur Rahman**

GitHub: https://github.com/abidur963
