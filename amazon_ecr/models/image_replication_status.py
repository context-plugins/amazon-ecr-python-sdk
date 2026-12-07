from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class ImageReplicationStatus(SdkBaseModel):
    region: Optional[str] = UNSET
    """The destination Region for the image replication."""

    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry to which the image belongs."""

    status: Optional[StatusOrStr] = UNSET
    """The image replication status."""

    failure_code: Optional[str] = Field(default=UNSET, alias="failureCode")
    """The failure code for a replication that has failed."""


class ImageReplicationStatusDict(TypedDict):
    region: NotRequired[str]
    registry_id: NotRequired[str]
    status: NotRequired[StatusOrStr]
    failure_code: NotRequired[str]
