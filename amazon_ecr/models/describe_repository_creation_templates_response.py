from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .repository_creation_template import RepositoryCreationTemplate, RepositoryCreationTemplateDict


class DescribeRepositoryCreationTemplatesResponse(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The registry ID associated with the request."""

    repository_creation_templates: Optional[list[RepositoryCreationTemplate]] = Field(
        default=UNSET, alias="repositoryCreationTemplates"
    )
    """The details of the repository creation templates."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future DescribeRepositoryCreationTemplates request. When the results of a
    DescribeRepositoryCreationTemplates request exceed maxResults, this value can be used to retrieve the next page of
    results. This value is null when there are no more results to return."""


class DescribeRepositoryCreationTemplatesResponseDict(TypedDict):
    registry_id: NotRequired[str]
    repository_creation_templates: NotRequired[list[RepositoryCreationTemplateDict]]
    next_token: NotRequired[str]
