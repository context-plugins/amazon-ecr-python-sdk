from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class BatchGetImageRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the images to describe. If you do
    not specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The repository that contains the images to describe."""

    image_ids: list[ImageIdentifier] = Field(alias="imageIds")
    """A list of image ID references that correspond to images to describe. The format of the imageIds reference is
    imageTag=tag or imageDigest=digest."""

    accepted_media_types: Optional[list[str]] = Field(default=UNSET, alias="acceptedMediaTypes")
    """The accepted media types for the request. Valid values: application/vnd.docker.distribution.manifest.v1+json |
    application/vnd.docker.distribution.manifest.v2+json | application/vnd.oci.image.manifest.v1+json"""


class BatchGetImageRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    image_ids: list[ImageIdentifierDict]
    accepted_media_types: NotRequired[list[str]]
