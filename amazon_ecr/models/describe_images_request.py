from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_images_filter import DescribeImagesFilter, DescribeImagesFilterDict
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class DescribeImagesRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository in which to describe
    images. If you do not specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The repository that contains the images to describe."""

    image_ids: Optional[list[ImageIdentifier]] = Field(default=UNSET, alias="imageIds")
    """The list of image IDs for the requested repository."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a previous paginated DescribeImages request where maxResults was used and the
    results exceeded the value of that parameter. Pagination continues from the end of the previous results that
    returned the nextToken value. This value is null when there are no more results to return. This option cannot be
    used when you specify images with imageIds."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of repository results returned by DescribeImages in paginated output. When this parameter is
    used, DescribeImages only returns maxResults results in a single page along with a nextToken response element. The
    remaining results of the initial request can be seen by sending another DescribeImages request with the returned
    nextToken value. This value can be between 1 and 1000. If this parameter is not used, then DescribeImages returns up
    to 100 results and a nextToken value, if applicable. This option cannot be used when you specify images with
    imageIds."""

    filter: Optional[DescribeImagesFilter] = UNSET


class DescribeImagesRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    image_ids: NotRequired[list[ImageIdentifierDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filter: NotRequired[DescribeImagesFilterDict]
