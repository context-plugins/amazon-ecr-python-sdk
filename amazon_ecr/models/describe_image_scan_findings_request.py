from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class DescribeImageScanFindingsRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository in which to describe
    the image scan findings for. If you do not specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The repository for the image for which to describe the scan findings."""

    image_id: ImageIdentifier = Field(alias="imageId")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a previous paginated DescribeImageScanFindings request where maxResults was
    used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results
    that returned the nextToken value. This value is null when there are no more results to return."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of image scan results returned by DescribeImageScanFindings in paginated output. When this
    parameter is used, DescribeImageScanFindings only returns maxResults results in a single page along with a nextToken
    response element. The remaining results of the initial request can be seen by sending another
    DescribeImageScanFindings request with the returned nextToken value. This value can be between 1 and 1000. If this
    parameter is not used, then DescribeImageScanFindings returns up to 100 results and a nextToken value, if
    applicable."""


class DescribeImageScanFindingsRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    image_id: ImageIdentifierDict
    next_token: NotRequired[str]
    max_results: NotRequired[int]
