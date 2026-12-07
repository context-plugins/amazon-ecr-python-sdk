<!-- Generated file — do not edit; regenerated with the SDK. -->

# AmazonEcrAmazonElasticContainerRegistryEcrApi — operations

Accessor: `client.amazon_ecr_amazon_elastic_container_registry_ecr_api` · Source: `amazon_ecr/apis/amazon_ecr_amazon_elastic_container_registry_ecr_api.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.amazon_ecr_amazon_elastic_container_registry_ecr_api.batch_get_image

- **Route**: `POST /#BatchGetImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_image(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetImageErrorBody]`
- **Error**: `BatchGetImageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_ecr/models/enums/x_amz_target.py` |
| `BatchGetImageErrorBody` | `amazon_ecr/errors/batch_get_image_error.py` |

### client.amazon_ecr_amazon_elastic_container_registry_ecr_api.create_repository

- **Route**: `POST /#CreateRepository`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_repository(x_amz_target: XAmzTargetCreateRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRepositoryErrorBody]`
- **Error**: `CreateRepositoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateRepositoryOrStr` | `amazon_ecr/models/enums/x_amz_target_create_repository.py` |
| `CreateRepositoryErrorBody` | `amazon_ecr/errors/create_repository_error.py` |

### client.amazon_ecr_amazon_elastic_container_registry_ecr_api.delete_repository

- **Route**: `POST /#DeleteRepository`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_repository(x_amz_target: XAmzTargetDeleteRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRepositoryErrorBody]`
- **Error**: `DeleteRepositoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRepositoryOrStr` | `amazon_ecr/models/enums/x_amz_target_delete_repository.py` |
| `DeleteRepositoryErrorBody` | `amazon_ecr/errors/delete_repository_error.py` |

### client.amazon_ecr_amazon_elastic_container_registry_ecr_api.describe_repositories

- **Route**: `POST /#DescribeRepositories`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_repositories(x_amz_target: XAmzTargetDescribeRepositoriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRepositoriesErrorBody]`
- **Error**: `DescribeRepositoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRepositoriesOrStr` | `amazon_ecr/models/enums/x_amz_target_describe_repositories.py` |
| `DescribeRepositoriesErrorBody` | `amazon_ecr/errors/describe_repositories_error.py` |

### client.amazon_ecr_amazon_elastic_container_registry_ecr_api.list_images

- **Route**: `POST /#ListImages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_images(x_amz_target: XAmzTargetListImagesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListImagesErrorBody]`
- **Error**: `ListImagesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListImagesOrStr` | `amazon_ecr/models/enums/x_amz_target_list_images.py` |
| `ListImagesErrorBody` | `amazon_ecr/errors/list_images_error.py` |

### client.amazon_ecr_amazon_elastic_container_registry_ecr_api.put_image

- **Route**: `POST /#PutImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_image(x_amz_target: XAmzTargetPutImageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutImageErrorBody]`
- **Error**: `PutImageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutImageOrStr` | `amazon_ecr/models/enums/x_amz_target_put_image.py` |
| `PutImageErrorBody` | `amazon_ecr/errors/put_image_error.py` |

