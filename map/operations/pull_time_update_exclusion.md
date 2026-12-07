<!-- Generated file — do not edit; regenerated with the SDK. -->

# PullTimeUpdateExclusion — operations

Accessor: `client.pull_time_update_exclusion` · Source: `amazon_ecr/apis/pull_time_update_exclusion.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.pull_time_update_exclusion.deregister_pull_time_update_exclusion

- **Route**: `POST /#DeregisterPullTimeUpdateExclusion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deregister_pull_time_update_exclusion(x_amz_target: XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterPullTimeUpdateExclusionErrorBody]`
- **Error**: `DeregisterPullTimeUpdateExclusionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApiOrStr` | `amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_pull_time_update_exclusion_api.py` |
| `DeregisterPullTimeUpdateExclusionErrorBody` | `amazon_ecr/errors/deregister_pull_time_update_exclusion_error.py` |

### client.pull_time_update_exclusion.list_pull_time_update_exclusions

- **Route**: `POST /#ListPullTimeUpdateExclusions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_pull_time_update_exclusions(x_amz_target: XAmzTargetListPullTimeUpdateExclusionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPullTimeUpdateExclusionsErrorBody]`
- **Error**: `ListPullTimeUpdateExclusionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPullTimeUpdateExclusionsOrStr` | `amazon_ecr/models/enums/x_amz_target_list_pull_time_update_exclusions.py` |
| `ListPullTimeUpdateExclusionsErrorBody` | `amazon_ecr/errors/list_pull_time_update_exclusions_error.py` |

### client.pull_time_update_exclusion.register_pull_time_update_exclusion

- **Route**: `POST /#RegisterPullTimeUpdateExclusion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def register_pull_time_update_exclusion(x_amz_target: XAmzTargetRegisterPullTimeUpdateExclusionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterPullTimeUpdateExclusionErrorBody]`
- **Error**: `RegisterPullTimeUpdateExclusionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterPullTimeUpdateExclusionOrStr` | `amazon_ecr/models/enums/x_amz_target_register_pull_time_update_exclusion.py` |
| `RegisterPullTimeUpdateExclusionErrorBody` | `amazon_ecr/errors/register_pull_time_update_exclusion_error.py` |

