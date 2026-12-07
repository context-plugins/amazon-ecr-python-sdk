from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SubjectIdentifier(SdkBaseModel):
    image_digest: str = Field(alias="imageDigest")
    """The digest of the image."""


class SubjectIdentifierDict(TypedDict):
    image_digest: str
