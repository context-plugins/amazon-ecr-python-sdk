from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .registry import Registry, RegistryDict


class DescribeRegistriesResponse(SdkBaseModel):
    registries: list[Registry]
    """An object that contains the details for a public registry."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future DescribeRepositories request. If the results of a DescribeRepositories
    request exceed maxResults, you can use this value to retrieve the next page of results. If there are no more
    results, this value is null."""


class DescribeRegistriesResponseDict(TypedDict):
    registries: list[RegistryDict]
    next_token: NotRequired[str]
