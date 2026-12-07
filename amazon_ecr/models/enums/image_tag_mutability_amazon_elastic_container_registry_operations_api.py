from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageTagMutabilityAmazonElasticContainerRegistryOperationsApi(str, Enum):
    """The tag mutability setting for the repository. If MUTABLE is specified, image tags can be overwritten. If
    IMMUTABLE is specified, all image tags within the repository will be immutable which will prevent them from being
    overwritten."""

    MUTABLE = "MUTABLE"
    IMMUTABLE = "IMMUTABLE"
    IMMUTABLE_WITH_EXCLUSION = "IMMUTABLE_WITH_EXCLUSION"
    MUTABLE_WITH_EXCLUSION = "MUTABLE_WITH_EXCLUSION"

    __str__ = str.__str__


ImageTagMutabilityAmazonElasticContainerRegistryOperationsApiOrStr: TypeAlias = Annotated[
    ImageTagMutabilityAmazonElasticContainerRegistryOperationsApi | str,
    open_enum_validator(ImageTagMutabilityAmazonElasticContainerRegistryOperationsApi),
]
