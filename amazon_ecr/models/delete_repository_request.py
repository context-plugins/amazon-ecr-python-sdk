from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteRepositoryRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry that contains the repository to delete. If you do
    not specify a registry, the default registry is assumed."""

    repository_name: str = Field(alias="repositoryName")
    """The name of the repository to delete."""

    force: Optional[bool] = UNSET
    """If true, deleting the repository force deletes the contents of the repository. If false, the repository must be
    empty before attempting to delete it."""


class DeleteRepositoryRequestDict(TypedDict):
    registry_id: NotRequired[str]
    repository_name: str
    force: NotRequired[bool]
