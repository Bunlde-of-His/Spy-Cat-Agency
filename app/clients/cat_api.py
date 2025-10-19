import httpx
from abc import ABC, abstractmethod
from fastapi import HTTPException, status
from app.core.config import settings


class ICatApiClient(ABC):
    """TheCatAPI Abstract Client Interface."""

    @abstractmethod
    async def validate_breed(self, breed: str) -> None:
        """
        Checks whether a cat breed exists.
        If not, throws an HTTPException.
        """
        pass


class CatApiClient(ICatApiClient):
    """
    TheCatAPI asynchronous client.
    Implements SRP and is responsible only for interaction with external APIs.
    """

    def __init__(self, url: str | None = None, api_key: str | None = None):
        self.url = url or settings.THECATAPI_URL
        self.api_key = api_key or getattr(settings, "THECATAPI_KEY", None)

    async def _get_breeds(self) -> list[dict]:
        """Asynchronously retrieves a list of all breeds from TheCatAPI."""
        headers = {"User-Agent": "SpyCatAgency/1.0"}
        if self.api_key:
            headers["x-api-key"] = self.api_key

        async with httpx.AsyncClient(timeout=3) as client:
            try:
                response = await client.get(self.url, headers=headers)
                response.raise_for_status()
                breeds = response.json()
                if not isinstance(breeds, list):
                    raise ValueError("Invalid response structure from TheCatAPI")
                return breeds
            except httpx.TimeoutException:
                print("Timeout contacting TheCatAPI — skipping validation.")
                return []
            except httpx.RequestError as e:
                print(f"TheCatAPI request failed: {e}")
                return []

    async def validate_breed(self, breed: str) -> None:
        """Checks if a breed exists."""
        if not breed or not breed.strip():
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Breed name cannot be empty",
            )

        normalized = breed.strip().lower()
        breeds = await self._get_breeds()

        if not breeds:
            print("Skipping breed validation (API unavailable).")
            return

        for item in breeds:
            if normalized in (
                    str(item.get("id", "")).lower(),
                    str(item.get("name", "")).lower(),
            ):
                return

        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Unknown cat breed '{breed}' according to TheCatAPI",
        )


class FakeCatApiClient(ICatApiClient):
    """
    Test mock for CatApiClient.
    Used if the external API is unavailable.
    """

    def __init__(self, valid_breeds: list[str] | None = None):
        self.valid_breeds = {b.lower() for b in (valid_breeds or ["bengal", "siamese", "persian"])}

    async def validate_breed(self, breed: str) -> None:
        if not breed or not breed.strip():
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Breed name cannot be empty",
            )

        if breed.strip().lower() not in self.valid_breeds:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"Fake validation: unknown breed '{breed}'",
            )
