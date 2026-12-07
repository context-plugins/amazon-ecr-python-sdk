from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.image_status_update_image_storage_class_response import ImageStatusUpdateImageStorageClassResponseOrStr
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class UpdateImageStorageClassResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository name associated with the request."""

    image_id: Optional[ImageIdentifier] = Field(default=UNSET, alias="imageId")
    image_status: Optional[ImageStatusUpdateImageStorageClassResponseOrStr] = Field(default=UNSET, alias="imageStatus")
    """The current status of the image after the call to UpdateImageStorageClass is complete. Valid values are ACTIVE,
    ARCHIVED, and ACTIVATING."""


class UpdateImageStorageClassResponseDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    image_id: NotRequired[ImageIdentifierDict]
    image_status: NotRequired[ImageStatusUpdateImageStorageClassResponseOrStr]
