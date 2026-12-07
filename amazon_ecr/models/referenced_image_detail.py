from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ReferencedImageDetail(SdkBaseModel):
    image_digest: Optional[str] = Field(default=UNSET, alias="imageDigest")
    """The sha256 digest of the image manifest."""

    image_size_in_bytes: Optional[int] = Field(default=UNSET, alias="imageSizeInBytes")
    """The size, in bytes, of the image in the repository. If the image is a manifest list, this is the max size of all
    manifests in the list. Beginning with Docker version 1.9, the Docker client compresses image layers before pushing
    them to a V2 Docker registry. The output of the docker images command shows the uncompressed image size, so it might
    return a larger image size than the image sizes that are returned by DescribeImages."""

    image_pushed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="imagePushedAt")
    """The date and time, expressed in standard JavaScript date format, which the current image tag was pushed to the
    repository at."""

    image_manifest_media_type: Optional[str] = Field(default=UNSET, alias="imageManifestMediaType")
    """The media type of the image manifest."""

    artifact_media_type: Optional[str] = Field(default=UNSET, alias="artifactMediaType")
    """The artifact media type of the image."""


class ReferencedImageDetailDict(TypedDict):
    image_digest: NotRequired[str]
    image_size_in_bytes: NotRequired[int]
    image_pushed_at: NotRequired[RFC3339DateTime]
    image_manifest_media_type: NotRequired[str]
    artifact_media_type: NotRequired[str]
