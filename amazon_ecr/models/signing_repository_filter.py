from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SigningRepositoryFilter(SdkBaseModel):
    filter: str
    """The filter value used to match repository names. When using WILDCARD_MATCH, the * character matches any sequence
    of characters. Examples: myapp/* - Matches all repositories starting with myapp/ */production - Matches all
    repositories ending with /production *prod* - Matches all repositories containing prod"""

    filter_type: Literal["WILDCARD_MATCH"] = Field(default="WILDCARD_MATCH", alias="filterType")
    """The type of filter to apply. Currently, only WILDCARD_MATCH is supported, which uses wildcard patterns to match
    repository names."""


class SigningRepositoryFilterDict(TypedDict):
    filter: str
    filter_type: Literal["WILDCARD_MATCH"]
