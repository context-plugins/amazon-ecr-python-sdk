from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource from which to remove tags. Currently, the only supported resource
    is an Amazon ECR repository."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """The keys of the tags to be removed."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
