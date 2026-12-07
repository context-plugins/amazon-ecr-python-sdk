from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_expired import StatusExpiredOrStr


class StartLifecyclePolicyPreviewResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository name associated with the request."""

    lifecycle_policy_text: Optional[str] = Field(default=UNSET, alias="lifecyclePolicyText")
    """The JSON repository policy text."""

    status: Optional[StatusExpiredOrStr] = UNSET
    """The status of the lifecycle policy preview request."""


class StartLifecyclePolicyPreviewResponseDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: NotRequired[str]
    lifecycle_policy_text: NotRequired[str]
    status: NotRequired[StatusExpiredOrStr]
