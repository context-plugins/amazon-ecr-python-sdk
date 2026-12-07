from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_scanning_configuration import ImageScanningConfiguration, ImageScanningConfigurationDict


class PutImageScanningConfigurationResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository name associated with the request."""

    image_scanning_configuration: Optional[ImageScanningConfiguration] = Field(
        default=UNSET, alias="imageScanningConfiguration"
    )


class PutImageScanningConfigurationResponseDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    image_scanning_configuration: NotRequired[ImageScanningConfigurationDict]
