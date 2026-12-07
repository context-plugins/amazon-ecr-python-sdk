<!-- Generated file — do not edit; regenerated with the SDK. -->

# RegistryPolicy — operations

Accessor: `client.registry_policy` · Source: `amazon_ecr/apis/registry_policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.registry_policy.delete_registry_policy

- **Route**: `POST /#DeleteRegistryPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_registry_policy(x_amz_target: XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRegistryPolicyErrorBody]`
- **Error**: `DeleteRegistryPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApiOrStr` | `amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_registry_policy_api.py` |
| `DeleteRegistryPolicyErrorBody` | `amazon_ecr/errors/delete_registry_policy_error.py` |

### client.registry_policy.get_registry_policy

- **Route**: `POST /#GetRegistryPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_registry_policy(x_amz_target: XAmzTargetGetRegistryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRegistryPolicyErrorBody]`
- **Error**: `GetRegistryPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRegistryPolicyOrStr` | `amazon_ecr/models/enums/x_amz_target_get_registry_policy.py` |
| `GetRegistryPolicyErrorBody` | `amazon_ecr/errors/get_registry_policy_error.py` |

### client.registry_policy.put_registry_policy

- **Route**: `POST /#PutRegistryPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_registry_policy(x_amz_target: XAmzTargetPutRegistryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRegistryPolicyErrorBody]`
- **Error**: `PutRegistryPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRegistryPolicyOrStr` | `amazon_ecr/models/enums/x_amz_target_put_registry_policy.py` |
| `PutRegistryPolicyErrorBody` | `amazon_ecr/errors/put_registry_policy_error.py` |

