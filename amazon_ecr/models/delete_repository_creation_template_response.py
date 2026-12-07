from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_creation_template import RepositoryCreationTemplate, RepositoryCreationTemplateDict


class DeleteRepositoryCreationTemplateResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    repository_creation_template: Optional[RepositoryCreationTemplate] = Field(
        default=UNSET, alias="repositoryCreationTemplate"
    )


class DeleteRepositoryCreationTemplateResponseDict(TypedDict):
    registry_id: NotRequired[str]
    repository_creation_template: NotRequired[RepositoryCreationTemplateDict]
