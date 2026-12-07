from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureCodeAmazonElasticContainerRegistryOperationsApi(str, Enum):
    """The failure code associated with the failure."""

    INVALID_LAYER_DIGEST = "InvalidLayerDigest"
    MISSING_LAYER_DIGEST = "MissingLayerDigest"

    __str__ = str.__str__


FailureCodeAmazonElasticContainerRegistryOperationsApiOrStr: TypeAlias = Annotated[
    FailureCodeAmazonElasticContainerRegistryOperationsApi | str,
    open_enum_validator(FailureCodeAmazonElasticContainerRegistryOperationsApi),
]
