<!-- Generated file — do not edit; regenerated with the SDK. -->

# SigningConfigurationApi — operations

Accessor: `client.signing_configuration_api` · Source: `amazon_ecr/apis/signing_configuration_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.signing_configuration_api.delete_signing_configuration

- **Route**: `POST /#DeleteSigningConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_signing_configuration(x_amz_target: XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSigningConfigurationErrorBody]`
- **Error**: `DeleteSigningConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApiOrStr` | `amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_signing_configuration_api.py` |
| `DeleteSigningConfigurationErrorBody` | `amazon_ecr/errors/delete_signing_configuration_error.py` |

### client.signing_configuration_api.get_signing_configuration

- **Route**: `POST /#GetSigningConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_signing_configuration(x_amz_target: XAmzTargetGetSigningConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSigningConfigurationErrorBody]`
- **Error**: `GetSigningConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSigningConfigurationOrStr` | `amazon_ecr/models/enums/x_amz_target_get_signing_configuration.py` |
| `GetSigningConfigurationErrorBody` | `amazon_ecr/errors/get_signing_configuration_error.py` |

### client.signing_configuration_api.put_signing_configuration

- **Route**: `POST /#PutSigningConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_signing_configuration(x_amz_target: XAmzTargetPutSigningConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutSigningConfigurationErrorBody]`
- **Error**: `PutSigningConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutSigningConfigurationOrStr` | `amazon_ecr/models/enums/x_amz_target_put_signing_configuration.py` |
| `PutSigningConfigurationErrorBody` | `amazon_ecr/errors/put_signing_configuration_error.py` |

