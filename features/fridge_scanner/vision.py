"""Image to ingredient list.

The rest of the feature only talks to `VisionProvider`, so switching AI provider
means adding one class here and changing one environment variable.
"""
import os
from typing import Protocol

from .schemas import DetectedItem

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_BYTES = 5 * 1024 * 1024


class VisionProvider(Protocol):
    def detect_items(self, image: bytes, mime_type: str) -> list[DetectedItem]:
        ...


class OpenAIVision:
    """TODO: call the OpenAI Responses API with the image and ask for JSON items."""

    def detect_items(self, image: bytes, mime_type: str) -> list[DetectedItem]:
        raise NotImplementedError


PROVIDERS = {"openai": OpenAIVision}


def get_provider() -> VisionProvider:
    name = os.getenv("FRIDGE_VISION_PROVIDER", "openai")
    try:
        return PROVIDERS[name]()
    except KeyError:
        raise RuntimeError(f"Unknown vision provider: {name}")


def validate_upload(image: bytes, mime_type: str) -> str | None:
    """Return an error message, or None if the upload is fine."""
    if mime_type not in ALLOWED_TYPES:
        return "Upload a JPEG, PNG or WebP image."
    if not image:
        return "The image is empty."
    if len(image) > MAX_BYTES:
        return "The image is larger than 5 MB."
    return None
