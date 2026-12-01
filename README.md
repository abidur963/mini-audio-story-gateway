# Mini Audio-Story & Notification Gateway

An integrated backend application built with **FastAPI, Strawberry GraphQL, Pydantic, and HTTPX**. The project combines story management, GraphQL queries, webhook notification processing, and external API communication.

## 1. Project Overview

The application combines three main modules:

1. **Story REST API:** Create, retrieve, update, partially update, and delete stories.
2. **GraphQL API:** Query stories by ID, category, and tag, and add new stories.
3. **Webhook & External API Integration:** Receive notification events, validate story references, and optionally retrieve external post data.

## 2. Technology Stack

- Python 3.14
- FastAPI
- Uvicorn
- Pydantic
- Strawberry GraphQL
- HTTPX
- Pydantic Settings
- Python Dotenv
- Pytest

## 3. Project Structure

```text
mini-audio-story-gateway/
│
├── app/
│   ├── main.py
│   │
│   ├── api/
│   │   └── routes/
│   │       ├── stories.py
│   │       └── webhooks.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── repositories/
│   │   └── story_repository.py
│   │
│   ├── schemas/
│   │   ├── story.py
│   │   └── webhook.py
│   │
│   ├── services/
│   │   ├── external_api.py
│   │   ├── story_service.py
│   │   └── webhook_service.py
│   │
│   └── graphql/
│       ├── __init__.py
│       ├── types.py
│       ├── schema.py
│       └── router.py
│
├── tests/
│   └── test_webhooks.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## 4. Installation and Setup

### Prerequisites

- Python 3.14 or compatible Python version
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd mini-audio-story-gateway
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the actual repository URL.

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

### Step 3: Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 5. Configuration

The application uses Pydantic Settings to manage external API configuration.

Default configuration:

```text
EXTERNAL_API_BASE_URL=https://jsonplaceholder.typicode.com
EXTERNAL_API_TIMEOUT=15.0
```

You can create a local `.env` file in the project root to override configuration values.

Example:

```env
EXTERNAL_API_BASE_URL=https://jsonplaceholder.typicode.com
EXTERNAL_API_TIMEOUT=15.0
```

**Security:** Never commit your real `.env` file or credentials to GitHub. Keep `.env` in `.gitignore`.

## 6. Run the Application

Start the development server:

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Application URL:

http://127.0.0.1:8000

### API Documentation

Swagger UI:

http://127.0.0.1:8000/docs

ReDoc:

http://127.0.0.1:8000/redoc

Health check:

http://127.0.0.1:8000/health

## 7. REST API Endpoints

The REST API provides story management operations.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/stories` | Create a story |
| GET | `/stories` | Retrieve all stories |
| GET | `/stories/{story_id}` | Retrieve one story |
| PUT | `/stories/{story_id}` | Replace a story |
| PATCH | `/stories/{story_id}` | Partially update a story |
| DELETE | `/stories/{story_id}` | Delete a story |

### Example: Create a Story

Endpoint:

```http
POST /stories
```

Request body:

```json
{
  "title": "The Hidden Island",
  "author": "Abid",
  "description": "An adventure on a mysterious island.",
  "category": "Adventure",
  "tags": ["island", "mystery"],
  "published": true
}
```

## 8. GraphQL API

GraphQL endpoint:

```text
/graphql
```

Open the endpoint in your browser to use the GraphiQL interface.

### Available Queries

- `allStories` — Retrieve all stories.
- `getStory` — Retrieve a story by ID.
- `storiesByCategory` — Filter stories by category.
- `storiesByTag` — Filter stories by tag.

### Available Mutation

- `addStory` — Create a new story through GraphQL.

The REST and GraphQL modules share the same in-memory story repository.

## 9. Webhook Integration

Webhook endpoint:

```http
POST /webhooks/notifications
```

The endpoint receives notification events and checks whether the referenced story exists.

### Example Request

```json
{
  "event": "story.published",
  "story_id": 1,
  "message": "Your story has been published.",
  "external_post_id": 1
}
```

### Processing Workflow

1. Receive the incoming notification.
2. Validate the request using Pydantic.
3. Check whether the referenced story exists.
4. Optionally retrieve an external post using HTTPX.
5. Return the notification processing result.

### Expected Responses

| HTTP Status | Meaning |
|---|---|
| 200 | Notification processed successfully |
| 404 | Referenced story not found |
| 422 | Invalid request data |
| 502 | External API request failed |

## 10. External API Integration

The application uses **JSONPlaceholder** as a demonstration external API.

Example external endpoint:

```text
https://jsonplaceholder.typicode.com/posts/1
```

HTTPX handles asynchronous HTTP requests, response validation, and connection errors.

The external post ID is optional in the webhook request.

**Integration note:** The current implementation demonstrates external API communication using JSONPlaceholder and a locally simulated webhook receiver. It does not yet establish a live connection to an Exoumic production webhook or service. Actual Exoumic integration requires its official API documentation and endpoint specifications.

## 11. Automated Testing

The project uses Pytest and FastAPI TestClient.

Run all tests:

```bash
python -m pytest -v
```

Run webhook tests only:

```bash
python -m pytest tests/test_webhooks.py -v
```

### Current Test Coverage

| Test | Expected Result |
|---|---|
| Missing story | HTTP 404 |
| Invalid webhook request | HTTP 422 |
| Successful webhook | HTTP 200 |

Latest verified test result:

```text
3 passed, 1 warning
```

The tests include a mocked external API response to avoid depending on a live external service.

## 12. Storage Limitation

The current story repository uses in-memory storage.

This means:

- Story data is shared between REST and GraphQL while the application is running.
- Data is not permanently stored.
- Restarting the application resets the story repository.

A database such as PostgreSQL can be integrated in a future version for persistent storage.

## 13. Future Improvements

- Integrate the actual Exoumic API when its specifications are available.
- Implement persistent database storage.
- Add authentication and authorization.
- Expand automated REST and GraphQL tests.
- Add production deployment and monitoring.

## 14. Author

**Project:** Mini Audio-Story & Notification Gateway

**Purpose:** Backend API integration, GraphQL, reverse API communication, webhook simulation, and automated testing.

**Framework:** FastAPI

---

*This project was developed as a backend integration and API engineering capstone.*
