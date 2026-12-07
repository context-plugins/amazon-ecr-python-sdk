from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_expired import StatusExpiredOrStr
from .lifecycle_policy_preview_result import LifecyclePolicyPreviewResult, LifecyclePolicyPreviewResultDict
from .lifecycle_policy_preview_summary import LifecyclePolicyPreviewSummary, LifecyclePolicyPreviewSummaryDict


class GetLifecyclePolicyPreviewResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository name associated with the request."""

    lifecycle_policy_text: Optional[str] = Field(default=UNSET, alias="lifecyclePolicyText")
    """The JSON lifecycle policy text."""

    status: Optional[StatusExpiredOrStr] = UNSET
    """The status of the lifecycle policy preview request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future GetLifecyclePolicyPreview request. When the results of a
    GetLifecyclePolicyPreview request exceed maxResults, this value can be used to retrieve the next page of results.
    This value is null when there are no more results to return."""

    preview_results: Optional[list[LifecyclePolicyPreviewResult]] = Field(default=UNSET, alias="previewResults")
    """The results of the lifecycle policy preview request."""

    summary: Optional[LifecyclePolicyPreviewSummary] = UNSET


class GetLifecyclePolicyPreviewResponseDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    lifecycle_policy_text: NotRequired[str]
    status: NotRequired[StatusExpiredOrStr]
    next_token: NotRequired[str]
    preview_results: NotRequired[list[LifecyclePolicyPreviewResultDict]]
    summary: NotRequired[LifecyclePolicyPreviewSummaryDict]
