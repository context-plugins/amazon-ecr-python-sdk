from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeregisterPullTimeUpdateExclusionRequest(SdkBaseModel):
    principal_arn: str = Field(alias="principalArn")
    """The ARN of the IAM principal to remove from the pull time update exclusion list."""


class DeregisterPullTimeUpdateExclusionRequestDict(TypedDict):
    principal_arn: str
