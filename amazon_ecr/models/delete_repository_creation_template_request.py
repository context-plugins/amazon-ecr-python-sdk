from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRepositoryCreationTemplateRequest(SdkBaseModel):
    prefix: str
    """The repository namespace prefix associated with the repository creation template."""


class DeleteRepositoryCreationTemplateRequestDict(TypedDict):
    prefix: str
