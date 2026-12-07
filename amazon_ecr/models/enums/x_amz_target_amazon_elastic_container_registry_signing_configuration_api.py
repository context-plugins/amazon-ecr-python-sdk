from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApi(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_SIGNING_CONFIGURATION = "AmazonEC2ContainerRegistry_V20150921.DeleteSigningConfiguration"

    __str__ = str.__str__


XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApi | str,
    open_enum_validator(XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApi),
]
