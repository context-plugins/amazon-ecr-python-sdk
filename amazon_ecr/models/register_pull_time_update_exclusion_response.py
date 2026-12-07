from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RegisterPullTimeUpdateExclusionResponse(SdkBaseModel):
    principal_arn: Optional[str] = Field(default=UNSET, alias="principalArn")
    """The ARN of the IAM principal that was added to the pull time update exclusion list."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, expressed in standard JavaScript date format, when the exclusion was created."""


class RegisterPullTimeUpdateExclusionResponseDict(TypedDict):
    principal_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
