from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RepositoryFilter(SdkBaseModel):
    filter: str
    """The repository filter details. When the PREFIX_MATCH filter type is specified, this value is required and should
    be the repository name prefix to configure replication for."""

    filter_type: Literal["PREFIX_MATCH"] = Field(default="PREFIX_MATCH", alias="filterType")
    """The repository filter type. The only supported value is PREFIX_MATCH, which is a repository name prefix specified
    with the filter parameter."""


class RepositoryFilterDict(TypedDict):
    filter: str
    filter_type: Literal["PREFIX_MATCH"]
