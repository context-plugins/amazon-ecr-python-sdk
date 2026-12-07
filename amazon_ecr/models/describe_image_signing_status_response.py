from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_identifier import ImageIdentifier, ImageIdentifierDict
from .image_signing_status import ImageSigningStatus, ImageSigningStatusDict


class DescribeImageSigningStatusResponse(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository."""

    image_id: Optional[ImageIdentifier] = Field(default=UNSET, alias="imageId")
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry."""

    signing_statuses: Optional[list[ImageSigningStatus]] = Field(default=UNSET, alias="signingStatuses")
    """A list of signing statuses for the specified image. Each status corresponds to a signing profile."""


class DescribeImageSigningStatusResponseDict(TypedDict):
    repository_name: NotRequired[str]
    image_id: NotRequired[ImageIdentifierDict]
    registry_id: NotRequired[str]
    signing_statuses: NotRequired[list[ImageSigningStatusDict]]
