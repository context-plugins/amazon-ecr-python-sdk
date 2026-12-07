from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) that identifies the resource for which to list the tags. Currently, the only
    supported resource is an Amazon ECR repository."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
