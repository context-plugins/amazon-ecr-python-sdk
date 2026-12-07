from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_identifier import ImageIdentifier, ImageIdentifierDict
from .image_scan_findings import ImageScanFindings, ImageScanFindingsDict
from .image_scan_status import ImageScanStatus, ImageScanStatusDict


class DescribeImageScanFindingsResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository name associated with the request."""

    image_id: Optional[ImageIdentifier] = Field(default=UNSET, alias="imageId")
    image_scan_status: Optional[ImageScanStatus] = Field(default=UNSET, alias="imageScanStatus")
    image_scan_findings: Optional[ImageScanFindings] = Field(default=UNSET, alias="imageScanFindings")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future DescribeImageScanFindings request. When the results of a
    DescribeImageScanFindings request exceed maxResults, this value can be used to retrieve the next page of results.
    This value is null when there are no more results to return."""


class DescribeImageScanFindingsResponseDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    image_id: NotRequired[ImageIdentifierDict]
    image_scan_status: NotRequired[ImageScanStatusDict]
    image_scan_findings: NotRequired[ImageScanFindingsDict]
    next_token: NotRequired[str]
