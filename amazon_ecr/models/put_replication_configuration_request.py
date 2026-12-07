from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .replication_configuration import ReplicationConfiguration, ReplicationConfigurationDict


class PutReplicationConfigurationRequest(SdkBaseModel):
    replication_configuration: ReplicationConfiguration = Field(alias="replicationConfiguration")


class PutReplicationConfigurationRequestDict(TypedDict):
    replication_configuration: ReplicationConfigurationDict
