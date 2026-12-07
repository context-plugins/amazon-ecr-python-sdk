from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_detail import ImageDetail, ImageDetailDict


class DescribeImagesResponse(SdkBaseModel):
    image_details: Optional[list[ImageDetail]] = Field(default=UNSET, alias="imageDetails")
    """A list of ImageDetail objects that contain data about the image."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future DescribeImages request. When the results of a DescribeImages request
    exceed maxResults, this value can be used to retrieve the next page of results. This value is null when there are no
    more results to return."""


class DescribeImagesResponseDict(TypedDict):
    image_details: NotRequired[list[ImageDetailDict]]
    next_token: NotRequired[str]
