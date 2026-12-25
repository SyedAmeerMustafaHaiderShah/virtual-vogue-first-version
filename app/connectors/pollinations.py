import base64
import re
import httpx
from app.connectors.base import ModelConnector
from app.config import settings


class PollinationsConnector(ModelConnector):
    """
    Multimodal Try-On connector using Pollinations Gen API (v1/chat/completions).
    Directly feeds Reference Image 1 (User) and Reference Image 2 (Garment)
    along with the full detailed prompt to the model.
    """

    async def generate(
        self,
        prompt: str,
        person_image_bytes: bytes,
        garment_image_bytes: bytes
    ) -> bytes:
        if not settings.POLLINATIONS_API_KEY:
            raise ValueError("POLLINATIONS_API_KEY is not set in .env")

        # 1. Convert both image files into Base64 Data URIs
        person_b64 = base64.b64encode(person_image_bytes).decode("utf-8")
        garment_b64 = base64.b64encode(garment_image_bytes).decode("utf-8")
        person_data_uri = f"data:image/jpeg;base64,{person_b64}"
        garment_data_uri = f"data:image/jpeg;base64,{garment_b64}"

        # 2. Preferred multimodal models for image-to-image virtual try-on
        # 'google/gemini-2.5-flash-image' or 'flux' from the official catalog
        active_model = settings.POLLINATIONS_MODEL or "google/gemini-2.5-flash-image"

        # 3. Construct OpenAI-compatible multimodal payload
        payload = {
            "model": active_model,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": (
                                "You are a professional fashion virtual try-on engine. "
                                "The first attached image is [Reference Image 1 — Model]. "
                                "The second attached image is [Reference Image 2 — Garment].\n\n"
                                f"{prompt}"
                            )
                        },
                        {
                            "type": "image_url",
                            "image_url": {"url": person_data_uri}
                        },
                        {
                            "type": "image_url",
                            "image_url": {"url": garment_data_uri}
                        }
                    ]
                }
            ]
        }

        headers = {
            "Authorization": f"Bearer {settings.POLLINATIONS_API_KEY}",
            "Content-Type": "application/json"
        }

        try:
            # 120-second timeout to allow GPU inference on dual-image inputs
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(
                    "https://gen.pollinations.ai/v1/chat/completions",
                    headers=headers,
                    json=payload
                )
                response.raise_for_status()
                data = response.json()

                # Extract assistant message content
                message_content = data["choices"][0]["message"]["content"]

                # Extract generated image URL (markdown link or direct URL)
                url_match = re.search(r"https?://[^\s\)\"\'\]]+", message_content)
                if not url_match:
                    # Check Link response header fallback
                    link_header = response.headers.get("link", "")
                    url_match = re.search(r"https?://[^\s\>\;]+", link_header)

                if not url_match:
                    raise RuntimeError(f"Model did not return an image URL. Response: {message_content}")

                generated_image_url = url_match.group(0).strip(">")

                # 4. Download and return the generated image bytes
                img_res = await client.get(generated_image_url)
                img_res.raise_for_status()
                return img_res.content

        except httpx.HTTPStatusError as exc:
            raise RuntimeError(
                f"Pollinations API error [{exc.response.status_code}]: {exc.response.text}"
            ) from exc
        except httpx.RequestError as exc:
            raise RuntimeError(f"Network error connecting to Pollinations: {str(exc)}") from exc
        except Exception as exc:
            raise RuntimeError(f"Try-On Generation failed: {str(exc)}") from exc