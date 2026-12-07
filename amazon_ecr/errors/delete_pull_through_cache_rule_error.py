from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeletePullThroughCacheRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeletePullThroughCacheRuleError:
    def map(self, status_code: int, content: bytes) -> DeletePullThroughCacheRuleErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_pull_through_cache_rule_error_mapper: Final[
    ErrorMapper[DeletePullThroughCacheRuleErrorBody]
] = _DeletePullThroughCacheRuleError()
