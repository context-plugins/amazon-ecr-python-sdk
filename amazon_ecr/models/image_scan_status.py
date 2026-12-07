from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_image_scan_status import StatusImageScanStatusOrStr


class ImageScanStatus(SdkBaseModel):
    status: Optional[StatusImageScanStatusOrStr] = UNSET
    """The current state of an image scan."""

    description: Optional[str] = UNSET
    """The description of the image scan status."""


class ImageScanStatusDict(TypedDict):
    status: NotRequired[StatusImageScanStatusOrStr]
    description: NotRequired[str]
