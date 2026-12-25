from google import genai
from google.genai import types
from app.connectors.base import ModelConnector
from app.config import settings


class GeminiConnector(ModelConnector):
    """
    Google AI Studio Connector for Nano Banana 2 (gemini-3.1-flash-image).
    Feeds Person Image + Garment Image + Prompt and requests IMAGE output.
    """

    async def generate(
        self,
        prompt: str,
        person_image_bytes: bytes,
        garment_image_bytes: bytes
    ) -> bytes:
        clean_key = settings.GEMINI_API_KEY.strip("\"' \t\r\n")
        if not clean_key:
            raise ValueError("GEMINI_API_KEY is not configured in .env")

        client = genai.Client(api_key=clean_key)
        model_name = settings.GEMINI_IMAGE_MODEL.replace("models/", "").strip() or "gemini-3.1-flash-image"

        try:
            # 1. Package Reference Image 1 (User), Reference Image 2 (Garment), and Prompt
            contents = [
                types.Part.from_bytes(data=person_image_bytes, mime_type="image/jpeg"),
                types.Part.from_bytes(data=garment_image_bytes, mime_type="image/jpeg"),
                prompt,
            ]

            # 2. Call generate_content requesting IMAGE output modality
            response = client.models.generate_content(
                model=model_name,
                contents=contents,
                config=types.GenerateContentConfig(
                    response_modalities=["IMAGE"],
                ),
            )

            # 3. Extract the generated image bytes
            if response.candidates:
                for candidate in response.candidates:
                    if candidate.content and candidate.content.parts:
                        for part in candidate.content.parts:
                            if hasattr(part, "inline_data") and part.inline_data:
                                return part.inline_data.data

            # 4. Fallback attempt via generate_images if modal output differs
            img_response = client.models.generate_images(
                model=model_name,
                prompt=prompt,
                config=types.GenerateImagesConfig(
                    number_of_images=1,
                    output_mime_type="image/jpeg",
                    aspect_ratio="3:4",
                    person_generation="ALLOW_ADULT",
                ),
            )
            if img_response.generated_images:
                return img_response.generated_images[0].image.image_bytes

            raise RuntimeError(f"Model {model_name} completed but returned no image bytes.")

        except Exception as exc:
            raise RuntimeError(f"Nano Banana 2 [{model_name}] error: {str(exc)}") from exc