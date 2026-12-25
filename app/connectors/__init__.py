from app import config # Import the module, not just the object
from app.connectors.base import ModelConnector
from app.connectors.mock import MockConnector
from app.connectors.gemini import GeminiConnector
from app.connectors.appnation import AppNationConnector
from app.connectors.pollinations import PollinationsConnector

def get_connector() -> ModelConnector:
    # Access settings directly from the config module to ensure it's fresh
    connector_type = config.settings.CONNECTOR_TYPE.lower().strip()

    if connector_type == "gemini":
        return GeminiConnector()
    elif connector_type == "pollinations":
        return PollinationsConnector()
    elif connector_type in ("appnation", "custom"):
        return AppNationConnector()
    else:
        return MockConnector()