from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict
from .enums.severity import SeverityOrStr


class ImageScanFinding(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name associated with the finding, usually a CVE number."""

    description: Optional[str] = UNSET
    """The description of the finding."""

    uri: Optional[str] = UNSET
    """A link containing additional details about the security vulnerability."""

    severity: Optional[SeverityOrStr] = UNSET
    """The finding severity."""

    attributes: Optional[list[Attribute]] = UNSET
    """A collection of attributes of the host from which the finding is generated."""


class ImageScanFindingDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    uri: NotRequired[str]
    severity: NotRequired[SeverityOrStr]
    attributes: NotRequired[list[AttributeDict]]
