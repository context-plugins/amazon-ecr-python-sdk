from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VulnerablePackage(SdkBaseModel):
    arch: Optional[str] = UNSET
    """The architecture of the vulnerable package."""

    epoch: Optional[int] = UNSET
    """The epoch of the vulnerable package."""

    file_path: Optional[str] = Field(default=UNSET, alias="filePath")
    """The file path of the vulnerable package."""

    name: Optional[str] = UNSET
    """The name of the vulnerable package."""

    package_manager: Optional[str] = Field(default=UNSET, alias="packageManager")
    """The package manager of the vulnerable package."""

    release: Optional[str] = UNSET
    """The release of the vulnerable package."""

    source_layer_hash: Optional[str] = Field(default=UNSET, alias="sourceLayerHash")
    """The source layer hash of the vulnerable package."""

    version: Optional[str] = UNSET
    """The version of the vulnerable package."""

    fixed_in_version: Optional[str] = Field(default=UNSET, alias="fixedInVersion")
    """The version of the package that contains the vulnerability fix."""


class VulnerablePackageDict(TypedDict):
    arch: NotRequired[str]
    epoch: NotRequired[int]
    file_path: NotRequired[str]
    name: NotRequired[str]
    package_manager: NotRequired[str]
    release: NotRequired[str]
    source_layer_hash: NotRequired[str]
    version: NotRequired[str]
    fixed_in_version: NotRequired[str]
