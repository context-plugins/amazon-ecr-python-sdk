from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartLifecyclePolicyPreviewErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartLifecyclePolicyPreviewError:
    def map(self, status_code: int, content: bytes) -> StartLifecyclePolicyPreviewErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_lifecycle_policy_preview_error_mapper: Final[
    ErrorMapper[StartLifecyclePolicyPreviewErrorBody]
] = _StartLifecyclePolicyPreviewError()
