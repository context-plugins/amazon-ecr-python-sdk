from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.artifact_status import ArtifactStatusOrStr


class ImageReferrer(SdkBaseModel):
    digest: str
    """The digest of the artifact manifest."""

    media_type: str = Field(alias="mediaType")
    """The media type of the artifact manifest."""

    artifact_type: Optional[str] = Field(default=UNSET, alias="artifactType")
    """A string identifying the type of artifact."""

    size: int
    """The size, in bytes, of the artifact."""

    annotations: Optional[dict[str, str]] = UNSET
    """A map of annotations associated with the artifact."""

    artifact_status: Optional[ArtifactStatusOrStr] = Field(default=UNSET, alias="artifactStatus")
    """The status of the artifact. Valid values are ACTIVE, ARCHIVED, or ACTIVATING."""


class ImageReferrerDict(TypedDict):
    digest: str
    media_type: str
    artifact_type: NotRequired[str]
    size: int
    annotations: NotRequired[dict[str, str]]
    artifact_status: NotRequired[ArtifactStatusOrStr]
