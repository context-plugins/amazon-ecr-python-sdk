from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApi(str, Enum):
    AMAZON_EC2_CONTAINER_REGISTRY_V20150921_CREATE_REPOSITORY_CREATION_TEMPLATE = "AmazonEC2ContainerRegistry_V20150921.CreateRepositoryCreationTemplate"

    __str__ = str.__str__


XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApi | str,
    open_enum_validator(XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApi),
]
