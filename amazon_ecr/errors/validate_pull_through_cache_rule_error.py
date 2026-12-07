from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ValidatePullThroughCacheRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ValidatePullThroughCacheRuleError:
    def map(self, status_code: int, content: bytes) -> ValidatePullThroughCacheRuleErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


validate_pull_through_cache_rule_error_mapper: Final[
    ErrorMapper[ValidatePullThroughCacheRuleErrorBody]
] = _ValidatePullThroughCacheRuleError()
