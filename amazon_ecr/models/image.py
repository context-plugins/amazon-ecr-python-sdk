from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class Image(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry containing the image."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository associated with the image."""

    image_id: Optional[ImageIdentifier] = Field(default=UNSET, alias="imageId")
    image_manifest: Optional[str] = Field(default=UNSET, alias="imageManifest")
    """The image manifest associated with the image."""

    image_manifest_media_type: Optional[str] = Field(default=UNSET, alias="imageManifestMediaType")
    """The manifest media type of the image."""


class ImageDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    image_id: NotRequired[ImageIdentifierDict]
    image_manifest: NotRequired[str]
    image_manifest_media_type: NotRequired[str]
