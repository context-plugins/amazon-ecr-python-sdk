from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeregisterPullTimeUpdateExclusionResponse(SdkBaseModel):
    principal_arn: Optional[str] = Field(default=UNSET, alias="principalArn")
    """The ARN of the IAM principal that was removed from the pull time update exclusion list."""


class DeregisterPullTimeUpdateExclusionResponseDict(TypedDict):
    principal_arn: NotRequired[str]
