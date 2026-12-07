from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_scanning_configuration import ImageScanningConfiguration, ImageScanningConfigurationDict


class PutImageScanningConfigurationRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository in which to update
    the image scanning configuration setting. If you do not specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository in which to update the image scanning configuration setting."""

    image_scanning_configuration: ImageScanningConfiguration = Field(alias="imageScanningConfiguration")


class PutImageScanningConfigurationRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    image_scanning_configuration: ImageScanningConfigurationDict
