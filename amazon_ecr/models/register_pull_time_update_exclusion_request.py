from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RegisterPullTimeUpdateExclusionRequest(SdkBaseModel):
    principal_arn: str = Field(alias="principalArn")
    """The ARN of the IAM principal to exclude from having image pull times recorded."""


class RegisterPullTimeUpdateExclusionRequestDict(TypedDict):
    principal_arn: str
