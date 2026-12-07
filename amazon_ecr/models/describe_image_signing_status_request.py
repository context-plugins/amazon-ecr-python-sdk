from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class DescribeImageSigningStatusRequest(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the image."""

    image_id: ImageIdentifier = Field(alias="imageId")
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository. If you do not
    specify a registry, the default registry is assumed."""


class DescribeImageSigningStatusRequestDict(TypedDict):
    repository_name: str
    image_id: ImageIdentifierDict
    registry_id: NotRequired[str]
