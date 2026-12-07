from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.artifact_status_list_image_referrers_filter import ArtifactStatusListImageReferrersFilterOrStr


class ListImageReferrersFilter(SdkBaseModel):
    artifact_types: Optional[list[str]] = Field(default=UNSET, alias="artifactTypes")
    """The artifact types with which to filter your ListImageReferrers results."""

    artifact_status: Optional[ArtifactStatusListImageReferrersFilterOrStr] = Field(
        default=UNSET, alias="artifactStatus"
    )
    """The artifact status with which to filter your ListImageReferrers results. Valid values are ACTIVE, ARCHIVED,
    ACTIVATING, or ANY. If not specified, only artifacts with ACTIVE status are returned."""


class ListImageReferrersFilterDict(TypedDict):
    artifact_types: NotRequired[list[str]]
    artifact_status: NotRequired[ArtifactStatusListImageReferrersFilterOrStr]
