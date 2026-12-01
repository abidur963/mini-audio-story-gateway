import httpx

from app.core.config import settings


class ExternalAPIService:

    def __init__(self):
        self.base_url = settings.external_api_base_url
        self.timeout = settings.external_api_timeout

    async def get_post(self, post_id: int) -> dict | None:
        """
        Retrieve one post from the external API.
        """

        url = f"{self.base_url}/posts/{post_id}"

        try:
            async with httpx.AsyncClient(
                timeout=self.timeout
            ) as client:

                response = await client.get(url)
                response.raise_for_status()

                return response.json()

        except httpx.HTTPStatusError as error:
            print("External API HTTP Error:", error)
            return None

        except httpx.RequestError as error:
            print("External API Connection Error:", error)
            return None


external_api_service = ExternalAPIService()