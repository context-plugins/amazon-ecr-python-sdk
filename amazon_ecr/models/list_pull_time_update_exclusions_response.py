from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPullTimeUpdateExclusionsResponse(SdkBaseModel):
    pull_time_update_exclusions: Optional[list[str]] = Field(default=UNSET, alias="pullTimeUpdateExclusions")
    """The list of IAM principal ARNs that are excluded from having their image pull times recorded."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListPullTimeUpdateExclusions request. When the results of a
    ListPullTimeUpdateExclusions request exceed maxResults, this value can be used to retrieve the next page of results.
    This value is null when there are no more results to return."""


class ListPullTimeUpdateExclusionsResponseDict(TypedDict):
    pull_time_update_exclusions: NotRequired[list[str]]
    next_token: NotRequired[str]
