from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class ListImagesResponse(SdkBaseModel):
    image_ids: Optional[list[ImageIdentifier]] = Field(default=UNSET, alias="imageIds")
    """The list of image IDs for the requested repository."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListImages request. When the results of a ListImages request exceed
    maxResults, this value can be used to retrieve the next page of results. This value is null when there are no more
    results to return."""


class ListImagesResponseDict(TypedDict):
    image_ids: NotRequired[list[ImageIdentifierDict]]
    next_token: NotRequired[str]
