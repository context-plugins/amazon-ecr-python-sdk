from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutImageRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository in which to put the
    image. If you do not specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository in which to put the image."""

    image_manifest: str = Field(alias="imageManifest")
    """The image manifest corresponding to the image to be uploaded."""

    image_manifest_media_type: Optional[str] = Field(default=UNSET, alias="imageManifestMediaType")
    """The media type of the image manifest. If you push an image manifest that does not contain the mediaType field,
    you must specify the imageManifestMediaType in the request."""

    image_tag: Optional[str] = Field(default=UNSET, alias="imageTag")
    """The tag to associate with the image. This parameter is optional."""

    image_digest: Optional[str] = Field(default=UNSET, alias="imageDigest")
    """The image digest of the image manifest corresponding to the image."""


class PutImageRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    image_manifest: str
    image_manifest_media_type: NotRequired[str]
    image_tag: NotRequired[str]
    image_digest: NotRequired[str]
