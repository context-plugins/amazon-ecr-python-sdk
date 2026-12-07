from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_image_referrers_filter import ListImageReferrersFilter, ListImageReferrersFilterDict
from .subject_identifier import SubjectIdentifier, SubjectIdentifierDict


class ListImageReferrersRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository in which to list
    image referrers. If you do not specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the subject image."""

    subject_id: SubjectIdentifier = Field(alias="subjectId")
    filter: Optional[ListImageReferrersFilter] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a previous paginated ListImageReferrers request where maxResults was used and
    the results exceeded the value of that parameter. Pagination continues from the end of the previous results that
    returned the nextToken value. This value is null when there are no more results to return. This token should be
    treated as an opaque identifier that is only used to retrieve the next items in a list and not for other
    programmatic purposes."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of image referrer results returned by ListImageReferrers in paginated output. When this
    parameter is used, ListImageReferrers only returns maxResults results in a single page along with a nextToken
    response element. The remaining results of the initial request can be seen by sending another ListImageReferrers
    request with the returned nextToken value. This value can be between 1 and 50. If this parameter is not used, then
    ListImageReferrers returns up to 20 results and a nextToken value, if applicable."""


class ListImageReferrersRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    subject_id: SubjectIdentifierDict
    filter: NotRequired[ListImageReferrersFilterDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
