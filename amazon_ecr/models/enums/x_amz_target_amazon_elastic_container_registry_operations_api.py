from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonElasticContainerRegistryOperationsApi(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_COMPLETE_LAYER_UPLOAD = "AmazonEC2ContainerRegistry_V20150921.CompleteLayerUpload"

    __str__ = str.__str__


XAmzTargetAmazonElasticContainerRegistryOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonElasticContainerRegistryOperationsApi | str,
    open_enum_validator(XAmzTargetAmazonElasticContainerRegistryOperationsApi),
]
