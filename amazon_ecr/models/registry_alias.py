from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_registry_alias import StatusRegistryAliasOrStr


class RegistryAlias(SdkBaseModel):
    name: str
    """The name of the registry alias."""

    status: StatusRegistryAliasOrStr
    """The status of the registry alias."""

    primary_registry_alias: bool = Field(alias="primaryRegistryAlias")
    """Indicates whether the registry alias is the primary alias for the registry. If true, the alias is the primary
    registry alias and is displayed in both the repository URL and the image URI used in the docker pull commands on the
    Amazon ECR Public Gallery. A registry alias that isn't the primary registry alias can be used in the repository URI
    in a docker pull command."""

    default_registry_alias: bool = Field(alias="defaultRegistryAlias")
    """Indicates whether the registry alias is the default alias for the registry. When the first public repository is
    created, your public registry is assigned a default registry alias."""


class RegistryAliasDict(TypedDict):
    name: str
    status: StatusRegistryAliasOrStr
    primary_registry_alias: bool
    default_registry_alias: bool
