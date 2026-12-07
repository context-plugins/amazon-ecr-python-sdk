from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPullTimeUpdateExclusionsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of pull time update exclusion results returned by ListPullTimeUpdateExclusions in paginated
    output. When this parameter is used, ListPullTimeUpdateExclusions only returns maxResults results in a single page
    along with a nextToken response element. The remaining results of the initial request can be seen by sending another
    ListPullTimeUpdateExclusions request with the returned nextToken value. This value can be between 1 and 1000. If
    this parameter is not used, then ListPullTimeUpdateExclusions returns up to 100 results and a nextToken value, if
    applicable."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a previous paginated ListPullTimeUpdateExclusions request where maxResults was
    used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results
    that returned the nextToken value. This value is null when there are no more results to return. This token should be
    treated as an opaque identifier that is only used to retrieve the next items in a list and not for other
    programmatic purposes."""


class ListPullTimeUpdateExclusionsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
