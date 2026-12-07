<!-- Generated file — do not edit; regenerated with the SDK. -->

# LifecyclePolicy — operations

Accessor: `client.lifecycle_policy` · Source: `amazon_ecr/apis/lifecycle_policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lifecycle_policy.delete_lifecycle_policy

- **Route**: `POST /#DeleteLifecyclePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_lifecycle_policy(x_amz_target: XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLifecyclePolicyErrorBody]`
- **Error**: `DeleteLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApiOrStr` | `amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_lifecycle_policy_api.py` |
| `DeleteLifecyclePolicyErrorBody` | `amazon_ecr/errors/delete_lifecycle_policy_error.py` |

### client.lifecycle_policy.get_lifecycle_policy

- **Route**: `POST /#GetLifecyclePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_lifecycle_policy(x_amz_target: XAmzTargetGetLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLifecyclePolicyErrorBody]`
- **Error**: `GetLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLifecyclePolicyOrStr` | `amazon_ecr/models/enums/x_amz_target_get_lifecycle_policy.py` |
| `GetLifecyclePolicyErrorBody` | `amazon_ecr/errors/get_lifecycle_policy_error.py` |

### client.lifecycle_policy.put_lifecycle_policy

- **Route**: `POST /#PutLifecyclePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_lifecycle_policy(x_amz_target: XAmzTargetPutLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutLifecyclePolicyErrorBody]`
- **Error**: `PutLifecyclePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutLifecyclePolicyOrStr` | `amazon_ecr/models/enums/x_amz_target_put_lifecycle_policy.py` |
| `PutLifecyclePolicyErrorBody` | `amazon_ecr/errors/put_lifecycle_policy_error.py` |

