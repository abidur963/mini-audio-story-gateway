from fastapi import FastAPI

from app.api.routes.stories import router as stories_router
from app.api.routes.webhooks import router as webhooks_router
from app.graphql.router import graphql_router


app = FastAPI(
    title="Mini Audio-Story & Notification Gateway",
    description="""
    Integrated backend application combining:

    1. GolpoJolpo REST API
    2. GolpoJolpo GraphQL API
    3. Exoumic Reverse API and Webhook Integration
    """,
    version="1.0.0",
)


# Register REST API routes
app.include_router(stories_router)


# Register Webhook routes
app.include_router(webhooks_router)


# Register GraphQL router
app.include_router(
    graphql_router,
    prefix="/graphql"
)


# HOME
@app.get("/", tags=["Home"])
async def home():
    return {
        "message": "Welcome to Mini Audio-Story & Notification Gateway",
        "status": "running",
        "version": "1.0.0"
    }


# HEALTH CHECK
@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "service": "Mini Audio-Story & Notification Gateway"
    }