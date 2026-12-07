from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .layer import Layer, LayerDict
from .layer_failure import LayerFailure, LayerFailureDict


class BatchCheckLayerAvailabilityResponse(SdkBaseModel):
    layers: Optional[list[Layer]] = UNSET
    """A list of image layer objects corresponding to the image layer references in the request."""

    failures: Optional[list[LayerFailure]] = UNSET
    """Any failures associated with the call."""


class BatchCheckLayerAvailabilityResponseDict(TypedDict):
    layers: NotRequired[list[LayerDict]]
    failures: NotRequired[list[LayerFailureDict]]
