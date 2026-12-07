from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_replication_backfill_result import StatusReplicationBackfillResultOrStr
from .image_identifier import ImageIdentifier, ImageIdentifierDict


class ReplicationBackfillResult(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the image."""

    image_id: ImageIdentifier = Field(alias="imageId")
    status: StatusReplicationBackfillResultOrStr
    """The replication status of the image."""

    failure_code: Optional[str] = Field(default=UNSET, alias="failureCode")
    """The failure code for a replication that has failed."""

    sub_image_failure_codes: Optional[list[str]] = Field(default=UNSET, alias="subImageFailureCodes")
    """The distinct failure codes for the images referenced by a manifest list that failed to replicate. Each failure
    code appears at most once, regardless of how many referenced images failed with that code. This field is present
    only when the image is a manifest list."""


class ReplicationBackfillResultDict(TypedDict):
    repository_name: str
    image_id: ImageIdentifierDict
    status: StatusReplicationBackfillResultOrStr
    failure_code: NotRequired[str]
    sub_image_failure_codes: NotRequired[list[str]]
