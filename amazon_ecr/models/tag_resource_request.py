from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the the resource to which to add tags. Currently, the only supported resource
    is an Amazon ECR repository."""

    tags: list[TagModel]
    """The tags to add to the resource. A tag is an array of key-value pairs. Tag keys can have a maximum character
    length of 128 characters, and tag values can have a maximum length of 256 characters."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
