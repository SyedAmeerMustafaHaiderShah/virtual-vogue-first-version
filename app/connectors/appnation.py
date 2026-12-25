import base64
import httpx
from app.connectors.base import ModelConnector
from app.config import settings


class AppNationConnector(ModelConnector):
    """Connector for AppNation.ai or custom-hosted REST try-on endpoints."""

    async def generate(
        self,
        prompt: str,
        person_image_bytes: bytes,
        garment_image_bytes: bytes
    ) -> bytes:
        endpoint_url = settings.MODEL_TRYON_URL or "https://api.appnation.ai/v1/tryon"
        
        headers = {}
        if settings.APPNATION_API_KEY:
            headers["Authorization"] = f"Bearer {settings.APPNATION_API_KEY}"

        files = {
            "person_image": ("person.jpg", person_image_bytes, "image/jpeg"),
            "garment_image": ("garment.jpg", garment_image_bytes, "image/jpeg"),
        }
        data = {"prompt": prompt}

        try:
            # 90-second timeout to allow image diffusion inference
            async with httpx.AsyncClient(timeout=90.0) as client:
                response = await client.post(
                    endpoint_url,
                    headers=headers,
                    data=data,
                    files=files
                )
                response.raise_for_status()

                # Case 1: API returns binary image directly
                content_type = response.headers.get("content-type", "")
                if "image" in content_type:
                    return response.content

                # Case 2: API returns JSON with base64 or URL
                json_data = response.json()
                if "image_base64" in json_data:
                    return base64.b64decode(json_data["image_base64"])
                elif "image_url" in json_data:
                    img_res = await client.get(json_data["image_url"])
                    img_res.raise_for_status()
                    return img_res.content
                else:
                    raise RuntimeError("AppNation API did not return an image or image_url.")

        except httpx.HTTPStatusError as exc:
            raise RuntimeError(
                f"AppNation API error [{exc.response.status_code}]: {exc.response.text}"
            ) from exc
        except httpx.RequestError as exc:
            raise RuntimeError(f"Network error connecting to {endpoint_url}: {str(exc)}") from exc
        except Exception as exc:
            raise RuntimeError(f"AppNation try-on failed: {str(exc)}") from exc