from abc import ABC, abstractmethod


class ModelConnector(ABC):
    """Abstract connector interface for virtual try-on AI models."""

    @abstractmethod
    async def generate(
        self,
        prompt: str,
        person_image_bytes: bytes,
        garment_image_bytes: bytes
    ) -> bytes:
        """
        Sends the compiled prompt, person image, and garment image to the model.
        Returns the raw bytes of the resulting generated image.
        """
        pass