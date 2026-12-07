from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .package_vulnerability_details import PackageVulnerabilityDetails, PackageVulnerabilityDetailsDict
from .remediation import Remediation, RemediationDict
from .resource import Resource, ResourceDict
from .score_details import ScoreDetails, ScoreDetailsDict


class EnhancedImageScanFinding(SdkBaseModel):
    aws_account_id: Optional[str] = Field(default=UNSET, alias="awsAccountId")
    """The Amazon Web Services account ID associated with the image."""

    description: Optional[str] = UNSET
    """The description of the finding."""

    finding_arn: Optional[str] = Field(default=UNSET, alias="findingArn")
    """The Amazon Resource Number (ARN) of the finding."""

    first_observed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstObservedAt")
    """The date and time that the finding was first observed."""

    last_observed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastObservedAt")
    """The date and time that the finding was last observed."""

    package_vulnerability_details: Optional[PackageVulnerabilityDetails] = Field(
        default=UNSET, alias="packageVulnerabilityDetails"
    )
    remediation: Optional[Remediation] = UNSET
    resources: Optional[list[Resource]] = UNSET
    """Contains information on the resources involved in a finding."""

    score: Optional[float] = UNSET
    """The Amazon Inspector score given to the finding."""

    score_details: Optional[ScoreDetails] = Field(default=UNSET, alias="scoreDetails")
    severity: Optional[str] = UNSET
    """The severity of the finding."""

    status: Optional[str] = UNSET
    """The status of the finding."""

    title: Optional[str] = UNSET
    """The title of the finding."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the finding."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the finding was last updated at."""

    fix_available: Optional[str] = Field(default=UNSET, alias="fixAvailable")
    """Details on whether a fix is available through a version update. This value can be YES, NO, or PARTIAL. A PARTIAL
    fix means that some, but not all, of the packages identified in the finding have fixes available through updated
    versions."""

    exploit_available: Optional[str] = Field(default=UNSET, alias="exploitAvailable")
    """If a finding discovered in your environment has an exploit available."""


class EnhancedImageScanFindingDict(TypedDict):
    aws_account_id: NotRequired[str]
    description: NotRequired[str]
    finding_arn: NotRequired[str]
    first_observed_at: NotRequired[RFC3339DateTime]
    last_observed_at: NotRequired[RFC3339DateTime]
    package_vulnerability_details: NotRequired[PackageVulnerabilityDetailsDict]
    remediation: NotRequired[RemediationDict]
    resources: NotRequired[list[ResourceDict]]
    score: NotRequired[float]
    score_details: NotRequired[ScoreDetailsDict]
    severity: NotRequired[str]
    status: NotRequired[str]
    title: NotRequired[str]
    type_: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    fix_available: NotRequired[str]
    exploit_available: NotRequired[str]
