from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_storage_class_update_image_storage_class_request import (
    TargetStorageClassUpdateImageStorageClassRequestOrStr,
)
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class UpdateImageStorageClassRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the image to transition. If you do
    not specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the image to transition."""

    image_id: ImageIdentifier = Field(alias="imageId")
    target_storage_class: TargetStorageClassUpdateImageStorageClassRequestOrStr = Field(alias="targetStorageClass")
    """The target storage class for the image."""


class UpdateImageStorageClassRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    image_id: ImageIdentifierDict
    target_storage_class: TargetStorageClassUpdateImageStorageClassRequestOrStr
