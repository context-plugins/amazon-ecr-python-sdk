from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.failure_code_amazon_elastic_container_registry_operations_api import (
    FailureCodeAmazonElasticContainerRegistryOperationsApiOrStr,
)


class LayerFailure(SdkBaseModel):
    layer_digest: Optional[str] = Field(default=UNSET, alias="layerDigest")
    """The layer digest associated with the failure."""

    failure_code: Optional[FailureCodeAmazonElasticContainerRegistryOperationsApiOrStr] = Field(
        default=UNSET, alias="failureCode"
    )
    """The failure code associated with the failure."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason for the failure."""


class LayerFailureDict(TypedDict):
    layer_digest: NotRequired[str]
    failure_code: NotRequired[FailureCodeAmazonElasticContainerRegistryOperationsApiOrStr]
    failure_reason: NotRequired[str]
