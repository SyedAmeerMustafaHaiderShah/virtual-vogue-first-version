from app.connectors.base import ModelConnector


class MockConnector(ModelConnector):
    """
    Mock AI connector for testing.
    Returns the user's reference image directly without calling external paid APIs.
    """

    async def generate(
        self,
        prompt: str,
        person_image_bytes: bytes,
        garment_image_bytes: bytes
    ) -> bytes:
        # Simulate successful AI image return using the input person image
        return person_image_bytes