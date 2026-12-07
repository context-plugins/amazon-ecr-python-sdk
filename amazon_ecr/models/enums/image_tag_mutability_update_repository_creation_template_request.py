from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageTagMutabilityUpdateRepositoryCreationTemplateRequest(str, Enum):
    """Updates the tag mutability setting for the repository. If this parameter is omitted, the default setting of
    MUTABLE will be used which will allow image tags to be overwritten. If IMMUTABLE is specified, all image tags within
    the repository will be immutable which will prevent them from being overwritten."""

    MUTABLE = "MUTABLE"
    IMMUTABLE = "IMMUTABLE"
    IMMUTABLE_WITH_EXCLUSION = "IMMUTABLE_WITH_EXCLUSION"
    MUTABLE_WITH_EXCLUSION = "MUTABLE_WITH_EXCLUSION"

    __str__ = str.__str__


ImageTagMutabilityUpdateRepositoryCreationTemplateRequestOrStr: TypeAlias = Annotated[
    ImageTagMutabilityUpdateRepositoryCreationTemplateRequest | str,
    open_enum_validator(ImageTagMutabilityUpdateRepositoryCreationTemplateRequest),
]
