<!-- Generated file — do not edit; regenerated with the SDK. -->

# PullThroughCacheRuleApi — operations

Accessor: `client.pull_through_cache_rule_api` · Source: `amazon_ecr/apis/pull_through_cache_rule_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.pull_through_cache_rule_api.create_pull_through_cache_rule

- **Route**: `POST /#CreatePullThroughCacheRule`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_pull_through_cache_rule(x_amz_target: XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePullThroughCacheRuleErrorBody]`
- **Error**: `CreatePullThroughCacheRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApiOrStr` | `amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_pull_through_cache_rule_api.py` |
| `CreatePullThroughCacheRuleErrorBody` | `amazon_ecr/errors/create_pull_through_cache_rule_error.py` |

### client.pull_through_cache_rule_api.delete_pull_through_cache_rule

- **Route**: `POST /#DeletePullThroughCacheRule`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_pull_through_cache_rule(x_amz_target: XAmzTargetDeletePullThroughCacheRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePullThroughCacheRuleErrorBody]`
- **Error**: `DeletePullThroughCacheRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeletePullThroughCacheRuleOrStr` | `amazon_ecr/models/enums/x_amz_target_delete_pull_through_cache_rule.py` |
| `DeletePullThroughCacheRuleErrorBody` | `amazon_ecr/errors/delete_pull_through_cache_rule_error.py` |

### client.pull_through_cache_rule_api.describe_pull_through_cache_rules

- **Route**: `POST /#DescribePullThroughCacheRules`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_pull_through_cache_rules(x_amz_target: XAmzTargetDescribePullThroughCacheRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePullThroughCacheRulesErrorBody]`
- **Error**: `DescribePullThroughCacheRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePullThroughCacheRulesOrStr` | `amazon_ecr/models/enums/x_amz_target_describe_pull_through_cache_rules.py` |
| `DescribePullThroughCacheRulesErrorBody` | `amazon_ecr/errors/describe_pull_through_cache_rules_error.py` |

### client.pull_through_cache_rule_api.update_pull_through_cache_rule

- **Route**: `POST /#UpdatePullThroughCacheRule`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_pull_through_cache_rule(x_amz_target: XAmzTargetUpdatePullThroughCacheRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePullThroughCacheRuleErrorBody]`
- **Error**: `UpdatePullThroughCacheRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePullThroughCacheRuleOrStr` | `amazon_ecr/models/enums/x_amz_target_update_pull_through_cache_rule.py` |
| `UpdatePullThroughCacheRuleErrorBody` | `amazon_ecr/errors/update_pull_through_cache_rule_error.py` |

### client.pull_through_cache_rule_api.validate_pull_through_cache_rule

- **Route**: `POST /#ValidatePullThroughCacheRule`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def validate_pull_through_cache_rule(x_amz_target: XAmzTargetValidatePullThroughCacheRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ValidatePullThroughCacheRuleErrorBody]`
- **Error**: `ValidatePullThroughCacheRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetValidatePullThroughCacheRuleOrStr` | `amazon_ecr/models/enums/x_amz_target_validate_pull_through_cache_rule.py` |
| `ValidatePullThroughCacheRuleErrorBody` | `amazon_ecr/errors/validate_pull_through_cache_rule_error.py` |

