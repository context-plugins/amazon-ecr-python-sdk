from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pull_through_cache_rule import PullThroughCacheRule, PullThroughCacheRuleDict


class DescribePullThroughCacheRulesResponse(SdkBaseModel):
    pull_through_cache_rules: Optional[list[PullThroughCacheRule]] = Field(default=UNSET, alias="pullThroughCacheRules")
    """The details of the pull through cache rules."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future DescribePullThroughCacheRulesRequest request. When the results of a
    DescribePullThroughCacheRulesRequest request exceed maxResults, this value can be used to retrieve the next page of
    results. This value is null when there are no more results to return."""


class DescribePullThroughCacheRulesResponseDict(TypedDict):
    pull_through_cache_rules: NotRequired[list[PullThroughCacheRuleDict]]
    next_token: NotRequired[str]
