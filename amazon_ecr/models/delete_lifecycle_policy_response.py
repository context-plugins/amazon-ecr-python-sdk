from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DeleteLifecyclePolicyResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository name associated with the request."""

    lifecycle_policy_text: Optional[str] = Field(default=UNSET, alias="lifecyclePolicyText")
    """The JSON lifecycle policy text."""

    last_evaluated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastEvaluatedAt")
    """The time stamp of the last time that the lifecycle policy was run."""


class DeleteLifecyclePolicyResponseDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    lifecycle_policy_text: NotRequired[str]
    last_evaluated_at: NotRequired[RFC3339DateTime]
