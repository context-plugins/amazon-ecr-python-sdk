from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ImageScanFindingsSummary(SdkBaseModel):
    image_scan_completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="imageScanCompletedAt")
    """The time of the last completed image scan."""

    vulnerability_source_updated_at: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="vulnerabilitySourceUpdatedAt"
    )
    """The time when the vulnerability data was last scanned."""

    finding_severity_counts: Optional[dict[str, int]] = Field(default=UNSET, alias="findingSeverityCounts")
    """The image vulnerability counts, sorted by severity."""


class ImageScanFindingsSummaryDict(TypedDict):
    image_scan_completed_at: NotRequired[RFC3339DateTime]
    vulnerability_source_updated_at: NotRequired[RFC3339DateTime]
    finding_severity_counts: NotRequired[dict[str, int]]
