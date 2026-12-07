from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .registry_alias import RegistryAlias, RegistryAliasDict


class Registry(SdkBaseModel):
    registry_id: str = Field(alias="registryId")
    """The Amazon Web Services account ID that's associated with the registry. If you do not specify a registry, the
    default public registry is assumed."""

    registry_arn: str = Field(alias="registryArn")
    """The Amazon Resource Name (ARN) of the public registry."""

    registry_uri: str = Field(alias="registryUri")
    """The URI of a public registry. The URI contains a universal prefix and the registry alias."""

    verified: bool
    """Indicates whether the account is a verified Amazon Web Services Marketplace vendor. If an account is verified,
    each public repository receives a verified account badge on the Amazon ECR Public Gallery."""

    aliases: list[RegistryAlias]
    """An array of objects that represents the aliases for a public registry."""


class RegistryDict(TypedDict):
    registry_id: str
    registry_arn: str
    registry_uri: str
    verified: bool
    aliases: list[RegistryAliasDict]
