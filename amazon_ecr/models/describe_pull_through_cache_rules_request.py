from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribePullThroughCacheRulesRequest(SdkBaseModel):
    registry_id: Optional[str] = Field(default=UNSET, alias="registryId")
    """The Amazon Web Services account ID associated with the registry to return the pull through cache rules for. If
    you do not specify a registry, the default registry is assumed."""

    ecr_repository_prefixes: Optional[list[str]] = Field(default=UNSET, alias="ecrRepositoryPrefixes")
    """The Amazon ECR repository prefixes associated with the pull through cache rules to return. If no repository
    prefix value is specified, all pull through cache rules are returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a previous paginated DescribePullThroughCacheRulesRequest request where
    maxResults was used and the results exceeded the value of that parameter. Pagination continues from the end of the
    previous results that returned the nextToken value. This value is null when there are no more results to return."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of pull through cache rules returned by DescribePullThroughCacheRulesRequest in paginated
    output. When this parameter is used, DescribePullThroughCacheRulesRequest only returns maxResults results in a
    single page along with a nextToken response element. The remaining results of the initial request can be seen by
    sending another DescribePullThroughCacheRulesRequest request with the returned nextToken value. This value can be
    between 1 and 1000. If this parameter is not used, then DescribePullThroughCacheRulesRequest returns up to 100
    results and a nextToken value, if applicab"""


class DescribePullThroughCacheRulesRequestDict(TypedDict):
    registry_id: NotRequired[str]
    ecr_repository_prefixes: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
