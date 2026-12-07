<!-- Generated file — do not edit; regenerated with the SDK. -->

# RepositoryPolicy — operations

Accessor: `client.repository_policy` · Source: `amazon_ecr/apis/repository_policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.repository_policy.delete_repository_policy

- **Route**: `POST /#DeleteRepositoryPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_repository_policy(x_amz_target: XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRepositoryPolicyErrorBody]`
- **Error**: `DeleteRepositoryPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApiOrStr` | `amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_repository_policy_api.py` |
| `DeleteRepositoryPolicyErrorBody` | `amazon_ecr/errors/delete_repository_policy_error.py` |

### client.repository_policy.get_repository_policy

- **Route**: `POST /#GetRepositoryPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_repository_policy(x_amz_target: XAmzTargetGetRepositoryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRepositoryPolicyErrorBody]`
- **Error**: `GetRepositoryPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRepositoryPolicyOrStr` | `amazon_ecr/models/enums/x_amz_target_get_repository_policy.py` |
| `GetRepositoryPolicyErrorBody` | `amazon_ecr/errors/get_repository_policy_error.py` |

### client.repository_policy.set_repository_policy

- **Route**: `POST /#SetRepositoryPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_repository_policy(x_amz_target: XAmzTargetSetRepositoryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetRepositoryPolicyErrorBody]`
- **Error**: `SetRepositoryPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetRepositoryPolicyOrStr` | `amazon_ecr/models/enums/x_amz_target_set_repository_policy.py` |
| `SetRepositoryPolicyErrorBody` | `amazon_ecr/errors/set_repository_policy_error.py` |

