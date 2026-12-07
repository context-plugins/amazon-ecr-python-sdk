from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_configuration import ReplicationConfiguration, ReplicationConfigurationDict


class DescribeRegistryResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    replication_configuration: Optional[ReplicationConfiguration] = Field(
        default=UNSET, alias="replicationConfiguration"
    )


class DescribeRegistryResponseDict(TypedDict):
    registry_id: NotRequired[str]
    replication_configuration: NotRequired[ReplicationConfigurationDict]
