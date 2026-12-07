from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_destination import ReplicationDestination, ReplicationDestinationDict
from .repository_filter import RepositoryFilter, RepositoryFilterDict


class ReplicationRule(SdkBaseModel):
    destinations: list[ReplicationDestination]
    """An array of objects representing the destination for a replication rule."""

    repository_filters: Optional[list[RepositoryFilter]] = Field(default=UNSET, alias="repositoryFilters")
    """An array of objects representing the filters for a replication rule. Specifying a repository filter for a
    replication rule provides a method for controlling which repositories in a private registry are replicated."""


class ReplicationRuleDict(TypedDict):
    destinations: list[ReplicationDestinationDict]
    repository_filters: NotRequired[list[RepositoryFilterDict]]
