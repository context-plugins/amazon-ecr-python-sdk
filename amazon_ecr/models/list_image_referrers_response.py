from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_referrer import ImageReferrer, ImageReferrerDict


class ListImageReferrersResponse(SdkBaseModel):
    referrers: Optional[list[ImageReferrer]] = UNSET
    """The list of artifacts associated with the subject image."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListImageReferrers request. When the results of a ListImageReferrers
    request exceed maxResults, this value can be used to retrieve the next page of results. This value is null when
    there are no more results to return."""


class ListImageReferrersResponseDict(TypedDict):
    referrers: NotRequired[list[ImageReferrerDict]]
    next_token: NotRequired[str]
