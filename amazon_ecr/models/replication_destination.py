from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ReplicationDestination(SdkBaseModel):
    region: str
    """The Region to replicate to."""

    registry_id: str = Field(alias="registryId")
    """The Amazon Web Services account ID of the Amazon ECR private registry to replicate to. When configuring
    cross-Region replication within your own registry, specify your own account ID."""


class ReplicationDestinationDict(TypedDict):
    region: str
    registry_id: str
