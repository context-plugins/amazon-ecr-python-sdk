from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enhanced_image_scan_finding import EnhancedImageScanFinding, EnhancedImageScanFindingDict
from .image_scan_finding import ImageScanFinding, ImageScanFindingDict


class ImageScanFindings(SdkBaseModel):
    image_scan_completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="imageScanCompletedAt")
    """The time of the last completed image scan."""

    vulnerability_source_updated_at: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="vulnerabilitySourceUpdatedAt"
    )
    """The time when the vulnerability data was last scanned."""

    finding_severity_counts: Optional[dict[str, int]] = Field(default=UNSET, alias="findingSeverityCounts")
    """The image vulnerability counts, sorted by severity."""

    findings: Optional[list[ImageScanFinding]] = UNSET
    """The findings from the image scan."""

    enhanced_findings: Optional[list[EnhancedImageScanFinding]] = Field(default=UNSET, alias="enhancedFindings")
    """Details about the enhanced scan findings from Amazon Inspector."""


class ImageScanFindingsDict(TypedDict):
    image_scan_completed_at: NotRequired[RFC3339DateTime]
    vulnerability_source_updated_at: NotRequired[RFC3339DateTime]
    finding_severity_counts: NotRequired[dict[str, int]]
    findings: NotRequired[list[ImageScanFindingDict]]
    enhanced_findings: NotRequired[list[EnhancedImageScanFindingDict]]
