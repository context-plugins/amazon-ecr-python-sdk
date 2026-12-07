from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_identifier import ImageIdentifier, ImageIdentifierDict
from .image_replication_status import ImageReplicationStatus, ImageReplicationStatusDict


class DescribeImageReplicationStatusResponse(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository name associated with the request."""

    image_id: Optional[ImageIdentifier] = Field(default=UNSET, alias="imageId")
    replication_statuses: Optional[list[ImageReplicationStatus]] = Field(default=UNSET, alias="replicationStatuses")
    """The replication status details for the images in the specified repository."""


class DescribeImageReplicationStatusResponseDict(TypedDict):
    repository_name: NotRequired[str]
    image_id: NotRequired[ImageIdentifierDict]
    replication_statuses: NotRequired[list[ImageReplicationStatusDict]]
