from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .replication_configuration import ReplicationConfiguration, ReplicationConfigurationDict


class PutReplicationConfigurationResponse(SdkBaseModel):
    replication_configuration: Optional[ReplicationConfiguration] = Field(
        default=UNSET, alias="replicationConfiguration"
    )


class PutReplicationConfigurationResponseDict(TypedDict):
    replication_configuration: NotRequired[ReplicationConfigurationDict]
