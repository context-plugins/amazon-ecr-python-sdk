from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .replication_rule import ReplicationRule, ReplicationRuleDict


class ReplicationConfiguration(SdkBaseModel):
    rules: list[ReplicationRule]
    """An array of objects representing the replication destinations and repository filters for a replication
    configuration."""


class ReplicationConfigurationDict(TypedDict):
    rules: list[ReplicationRuleDict]
