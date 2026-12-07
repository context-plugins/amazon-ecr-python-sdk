from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_details import ResourceDetails, ResourceDetailsDict


class Resource(SdkBaseModel):
    details: Optional[ResourceDetails] = UNSET
    id: Optional[str] = UNSET
    """The ID of the resource."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags attached to the resource."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of resource."""


class ResourceDict(TypedDict):
    details: NotRequired[ResourceDetailsDict]
    id: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    type_: NotRequired[str]
