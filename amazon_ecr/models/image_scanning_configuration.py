from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageScanningConfiguration(SdkBaseModel):
    scan_on_push: Optional[bool] = Field(default=UNSET, alias="scanOnPush")
    """The setting that determines whether images are scanned after being pushed to a repository. If set to true, images
    will be scanned after being pushed. If this parameter is not specified, it will default to false and images will not
    be scanned unless a scan is manually started with the API_StartImageScan API."""


class ImageScanningConfigurationDict(TypedDict):
    scan_on_push: NotRequired[bool]
