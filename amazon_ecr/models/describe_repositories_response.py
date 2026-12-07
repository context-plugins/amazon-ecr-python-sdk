from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository import Repository, RepositoryDict


class DescribeRepositoriesResponse(SdkBaseModel):
    repositories: Optional[list[Repository]] = UNSET
    """A list of repository objects corresponding to valid repositories."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future DescribeRepositories request. When the results of a
    DescribeRepositories request exceed maxResults, this value can be used to retrieve the next page of results. This
    value is null when there are no more results to return."""


class DescribeRepositoriesResponseDict(TypedDict):
    repositories: NotRequired[list[RepositoryDict]]
    next_token: NotRequired[str]
