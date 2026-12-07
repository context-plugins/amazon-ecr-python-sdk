from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class BatchDeleteImageRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the image to delete. If you do not
    specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The repository that contains the image to delete."""

    image_ids: list[ImageIdentifier] = Field(alias="imageIds")
    """A list of image ID references that correspond to images to delete. The format of the imageIds reference is
    imageTag=tag or imageDigest=digest."""


class BatchDeleteImageRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    image_ids: list[ImageIdentifierDict]
