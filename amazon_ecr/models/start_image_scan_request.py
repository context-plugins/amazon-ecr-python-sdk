from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class StartImageScanRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository in which to start an
    image scan request. If you do not specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the images to scan."""

    image_id: ImageIdentifier = Field(alias="imageId")


class StartImageScanRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    image_id: ImageIdentifierDict
