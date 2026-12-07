from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ScanningRepositoryFilter(SdkBaseModel):
    filter: str
    """The filter to use when scanning."""

    filter_type: Literal["WILDCARD"] = Field(default="WILDCARD", alias="filterType")
    """The type associated with the filter."""


class ScanningRepositoryFilterDict(TypedDict):
    filter: str
    filter_type: Literal["WILDCARD"]
