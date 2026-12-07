<!-- Generated file — do not edit; regenerated with the SDK. -->

# RepositoryCreationTemplateApi — operations

Accessor: `client.repository_creation_template_api` · Source: `amazon_ecr/apis/repository_creation_template_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.repository_creation_template_api.create_repository_creation_template

- **Route**: `POST /#CreateRepositoryCreationTemplate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_repository_creation_template(x_amz_target: XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRepositoryCreationTemplateErrorBody]`
- **Error**: `CreateRepositoryCreationTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr` | `amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_repository_creation_template_api.py` |
| `CreateRepositoryCreationTemplateErrorBody` | `amazon_ecr/errors/create_repository_creation_template_error.py` |

### client.repository_creation_template_api.delete_repository_creation_template

- **Route**: `POST /#DeleteRepositoryCreationTemplate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_repository_creation_template(x_amz_target: XAmzTargetDeleteRepositoryCreationTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRepositoryCreationTemplateErrorBody]`
- **Error**: `DeleteRepositoryCreationTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRepositoryCreationTemplateOrStr` | `amazon_ecr/models/enums/x_amz_target_delete_repository_creation_template.py` |
| `DeleteRepositoryCreationTemplateErrorBody` | `amazon_ecr/errors/delete_repository_creation_template_error.py` |

### client.repository_creation_template_api.describe_repository_creation_templates

- **Route**: `POST /#DescribeRepositoryCreationTemplates`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_repository_creation_templates(x_amz_target: XAmzTargetDescribeRepositoryCreationTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRepositoryCreationTemplatesErrorBody]`
- **Error**: `DescribeRepositoryCreationTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRepositoryCreationTemplatesOrStr` | `amazon_ecr/models/enums/x_amz_target_describe_repository_creation_templates.py` |
| `DescribeRepositoryCreationTemplatesErrorBody` | `amazon_ecr/errors/describe_repository_creation_templates_error.py` |

### client.repository_creation_template_api.update_repository_creation_template

- **Route**: `POST /#UpdateRepositoryCreationTemplate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_repository_creation_template(x_amz_target: XAmzTargetUpdateRepositoryCreationTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRepositoryCreationTemplateErrorBody]`
- **Error**: `UpdateRepositoryCreationTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRepositoryCreationTemplateOrStr` | `amazon_ecr/models/enums/x_amz_target_update_repository_creation_template.py` |
| `UpdateRepositoryCreationTemplateErrorBody` | `amazon_ecr/errors/update_repository_creation_template_error.py` |

