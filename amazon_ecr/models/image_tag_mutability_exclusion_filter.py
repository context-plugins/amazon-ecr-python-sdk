from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ImageTagMutabilityExclusionFilter(SdkBaseModel):
    filter_type: Literal["WILDCARD"] = Field(default="WILDCARD", alias="filterType")
    """The type of filter to apply for excluding image tags from mutability settings."""

    filter: str
    """The filter value used to match image tags for exclusion from mutability settings."""


class ImageTagMutabilityExclusionFilterDict(TypedDict):
    filter_type: Literal["WILDCARD"]
    filter: str
