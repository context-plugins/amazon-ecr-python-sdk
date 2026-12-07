from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchCheckLayerAvailabilityErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchCheckLayerAvailabilityError:
    def map(self, status_code: int, content: bytes) -> BatchCheckLayerAvailabilityErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_check_layer_availability_error_mapper: Final[
    ErrorMapper[BatchCheckLayerAvailabilityErrorBody]
] = _BatchCheckLayerAvailabilityError()
