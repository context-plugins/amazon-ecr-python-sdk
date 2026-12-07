from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageIdentifier(SdkBaseModel):
    image_digest: Optional[str] = Field(default=UNSET, alias="imageDigest")
    """The sha256 digest of the image manifest."""

    image_tag: Optional[str] = Field(default=UNSET, alias="imageTag")
    """The tag used for the image."""


class ImageIdentifierDict(TypedDict):
    image_digest: NotRequired[str]
    image_tag: NotRequired[str]
