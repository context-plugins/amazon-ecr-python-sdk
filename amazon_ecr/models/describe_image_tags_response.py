from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_tag_detail import ImageTagDetail, ImageTagDetailDict


class DescribeImageTagsResponse(SdkBaseModel):
    image_tag_details: Optional[list[ImageTagDetail]] = Field(default=UNSET, alias="imageTagDetails")
    """The image tag details for the images in the requested repository."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future DescribeImageTags request. When the results of a DescribeImageTags
    request exceed maxResults, you can use this value to retrieve the next page of results. If there are no more results
    to return, this value is null."""


class DescribeImageTagsResponseDict(TypedDict):
    image_tag_details: NotRequired[list[ImageTagDetailDict]]
    next_token: NotRequired[str]
