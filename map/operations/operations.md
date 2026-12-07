<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_ecr/apis/operations.py` · 35 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.batch_check_layer_availability

- **Route**: `POST /#BatchCheckLayerAvailability`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_check_layer_availability(x_amz_target: XAmzTargetBatchCheckLayerAvailabilityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchCheckLayerAvailabilityErrorBody]`
- **Error**: `BatchCheckLayerAvailabilityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchCheckLayerAvailabilityOrStr` | `amazon_ecr/models/enums/x_amz_target_batch_check_layer_availability.py` |
| `BatchCheckLayerAvailabilityErrorBody` | `amazon_ecr/errors/batch_check_layer_availability_error.py` |

### client.operations.batch_delete_image

- **Route**: `POST /#BatchDeleteImage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_delete_image(x_amz_target: XAmzTargetBatchDeleteImageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDeleteImageErrorBody]`
- **Error**: `BatchDeleteImageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchDeleteImageOrStr` | `amazon_ecr/models/enums/x_amz_target_batch_delete_image.py` |
| `BatchDeleteImageErrorBody` | `amazon_ecr/errors/batch_delete_image_error.py` |

### client.operations.batch_get_repository_scanning_configuration

- **Route**: `POST /#BatchGetRepositoryScanningConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def batch_get_repository_scanning_configuration(x_amz_target: XAmzTargetBatchGetRepositoryScanningConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetRepositoryScanningConfigurationErrorBody]`
- **Error**: `BatchGetRepositoryScanningConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetRepositoryScanningConfigurationOrStr` | `amazon_ecr/models/enums/x_amz_target_batch_get_repository_scanning_configuration.py` |
| `BatchGetRepositoryScanningConfigurationErrorBody` | `amazon_ecr/errors/batch_get_repository_scanning_configuration_error.py` |

### client.operations.complete_layer_upload

- **Route**: `POST /#CompleteLayerUpload`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def complete_layer_upload(x_amz_target: XAmzTargetAmazonElasticContainerRegistryOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CompleteLayerUploadErrorBody]`
- **Error**: `CompleteLayerUploadErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonElasticContainerRegistryOperationsApiOrStr` | `amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_operations_api.py` |
| `CompleteLayerUploadErrorBody` | `amazon_ecr/errors/complete_layer_upload_error.py` |

### client.operations.describe_image_replication_status

- **Route**: `POST /#DescribeImageReplicationStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_image_replication_status(x_amz_target: XAmzTargetDescribeImageReplicationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeImageReplicationStatusErrorBody]`
- **Error**: `DescribeImageReplicationStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeImageReplicationStatusOrStr` | `amazon_ecr/models/enums/x_amz_target_describe_image_replication_status.py` |
| `DescribeImageReplicationStatusErrorBody` | `amazon_ecr/errors/describe_image_replication_status_error.py` |

### client.operations.describe_image_scan_findings

- **Route**: `POST /#DescribeImageScanFindings`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_image_scan_findings(x_amz_target: XAmzTargetDescribeImageScanFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeImageScanFindingsErrorBody]`
- **Error**: `DescribeImageScanFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeImageScanFindingsOrStr` | `amazon_ecr/models/enums/x_amz_target_describe_image_scan_findings.py` |
| `DescribeImageScanFindingsErrorBody` | `amazon_ecr/errors/describe_image_scan_findings_error.py` |

### client.operations.describe_image_signing_status

- **Route**: `POST /#DescribeImageSigningStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_image_signing_status(x_amz_target: XAmzTargetDescribeImageSigningStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeImageSigningStatusErrorBody]`
- **Error**: `DescribeImageSigningStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeImageSigningStatusOrStr` | `amazon_ecr/models/enums/x_amz_target_describe_image_signing_status.py` |
| `DescribeImageSigningStatusErrorBody` | `amazon_ecr/errors/describe_image_signing_status_error.py` |

### client.operations.describe_image_tags

- **Route**: `POST /#DescribeImageTags`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_image_tags(x_amz_target: XAmzTargetDescribeImageTagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeImageTagsErrorBody]`
- **Error**: `DescribeImageTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeImageTagsOrStr` | `amazon_ecr/models/enums/x_amz_target_describe_image_tags.py` |
| `DescribeImageTagsErrorBody` | `amazon_ecr/errors/describe_image_tags_error.py` |

### client.operations.describe_images

- **Route**: `POST /#DescribeImages`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_images(x_amz_target: XAmzTargetDescribeImagesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeImagesErrorBody]`
- **Error**: `DescribeImagesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeImagesOrStr` | `amazon_ecr/models/enums/x_amz_target_describe_images.py` |
| `DescribeImagesErrorBody` | `amazon_ecr/errors/describe_images_error.py` |

### client.operations.describe_registries

- **Route**: `POST /#DescribeRegistries`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_registries(x_amz_target: XAmzTargetDescribeRegistriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRegistriesErrorBody]`
- **Error**: `DescribeRegistriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRegistriesOrStr` | `amazon_ecr/models/enums/x_amz_target_describe_registries.py` |
| `DescribeRegistriesErrorBody` | `amazon_ecr/errors/describe_registries_error.py` |

### client.operations.describe_registry

- **Route**: `POST /#DescribeRegistry`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_registry(x_amz_target: XAmzTargetDescribeRegistryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRegistryErrorBody]`
- **Error**: `DescribeRegistryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRegistryOrStr` | `amazon_ecr/models/enums/x_amz_target_describe_registry.py` |
| `DescribeRegistryErrorBody` | `amazon_ecr/errors/describe_registry_error.py` |

### client.operations.describe_replication_backfill_results

- **Route**: `POST /#DescribeReplicationBackfillResults`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_replication_backfill_results(x_amz_target: XAmzTargetDescribeReplicationBackfillResultsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReplicationBackfillResultsErrorBody]`
- **Error**: `DescribeReplicationBackfillResultsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReplicationBackfillResultsOrStr` | `amazon_ecr/models/enums/x_amz_target_describe_replication_backfill_results.py` |
| `DescribeReplicationBackfillResultsErrorBody` | `amazon_ecr/errors/describe_replication_backfill_results_error.py` |

### client.operations.get_account_setting

- **Route**: `POST /#GetAccountSetting`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_account_setting(x_amz_target: XAmzTargetGetAccountSettingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAccountSettingErrorBody]`
- **Error**: `GetAccountSettingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAccountSettingOrStr` | `amazon_ecr/models/enums/x_amz_target_get_account_setting.py` |
| `GetAccountSettingErrorBody` | `amazon_ecr/errors/get_account_setting_error.py` |

### client.operations.get_authorization_token

- **Route**: `POST /#GetAuthorizationToken`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_authorization_token(x_amz_target: XAmzTargetGetAuthorizationTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAuthorizationTokenErrorBody]`
- **Error**: `GetAuthorizationTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAuthorizationTokenOrStr` | `amazon_ecr/models/enums/x_amz_target_get_authorization_token.py` |
| `GetAuthorizationTokenErrorBody` | `amazon_ecr/errors/get_authorization_token_error.py` |

### client.operations.get_download_url_for_layer

- **Route**: `POST /#GetDownloadUrlForLayer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_download_url_for_layer(x_amz_target: XAmzTargetGetDownloadUrlForLayerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDownloadUrlForLayerErrorBody]`
- **Error**: `GetDownloadUrlForLayerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDownloadUrlForLayerOrStr` | `amazon_ecr/models/enums/x_amz_target_get_download_url_for_layer.py` |
| `GetDownloadUrlForLayerErrorBody` | `amazon_ecr/errors/get_download_url_for_layer_error.py` |

### client.operations.get_lifecycle_policy_preview

- **Route**: `POST /#GetLifecyclePolicyPreview`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_lifecycle_policy_preview(x_amz_target: XAmzTargetGetLifecyclePolicyPreviewOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLifecyclePolicyPreviewErrorBody]`
- **Error**: `GetLifecyclePolicyPreviewErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLifecyclePolicyPreviewOrStr` | `amazon_ecr/models/enums/x_amz_target_get_lifecycle_policy_preview.py` |
| `GetLifecyclePolicyPreviewErrorBody` | `amazon_ecr/errors/get_lifecycle_policy_preview_error.py` |

### client.operations.get_registry_catalog_data

- **Route**: `POST /#GetRegistryCatalogData`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_registry_catalog_data(x_amz_target: XAmzTargetGetRegistryCatalogDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRegistryCatalogDataErrorBody]`
- **Error**: `GetRegistryCatalogDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRegistryCatalogDataOrStr` | `amazon_ecr/models/enums/x_amz_target_get_registry_catalog_data.py` |
| `GetRegistryCatalogDataErrorBody` | `amazon_ecr/errors/get_registry_catalog_data_error.py` |

### client.operations.get_registry_scanning_configuration

- **Route**: `POST /#GetRegistryScanningConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_registry_scanning_configuration(x_amz_target: XAmzTargetGetRegistryScanningConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRegistryScanningConfigurationErrorBody]`
- **Error**: `GetRegistryScanningConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRegistryScanningConfigurationOrStr` | `amazon_ecr/models/enums/x_amz_target_get_registry_scanning_configuration.py` |
| `GetRegistryScanningConfigurationErrorBody` | `amazon_ecr/errors/get_registry_scanning_configuration_error.py` |

### client.operations.get_repository_catalog_data

- **Route**: `POST /#GetRepositoryCatalogData`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_repository_catalog_data(x_amz_target: XAmzTargetGetRepositoryCatalogDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRepositoryCatalogDataErrorBody]`
- **Error**: `GetRepositoryCatalogDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRepositoryCatalogDataOrStr` | `amazon_ecr/models/enums/x_amz_target_get_repository_catalog_data.py` |
| `GetRepositoryCatalogDataErrorBody` | `amazon_ecr/errors/get_repository_catalog_data_error.py` |

### client.operations.initiate_layer_upload

- **Route**: `POST /#InitiateLayerUpload`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def initiate_layer_upload(x_amz_target: XAmzTargetInitiateLayerUploadOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, InitiateLayerUploadErrorBody]`
- **Error**: `InitiateLayerUploadErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetInitiateLayerUploadOrStr` | `amazon_ecr/models/enums/x_amz_target_initiate_layer_upload.py` |
| `InitiateLayerUploadErrorBody` | `amazon_ecr/errors/initiate_layer_upload_error.py` |

### client.operations.list_image_referrers

- **Route**: `POST /#ListImageReferrers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_image_referrers(x_amz_target: XAmzTargetListImageReferrersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListImageReferrersErrorBody]`
- **Error**: `ListImageReferrersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListImageReferrersOrStr` | `amazon_ecr/models/enums/x_amz_target_list_image_referrers.py` |
| `ListImageReferrersErrorBody` | `amazon_ecr/errors/list_image_referrers_error.py` |

### client.operations.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_ecr/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_ecr/errors/list_tags_for_resource_error.py` |

### client.operations.put_account_setting

- **Route**: `POST /#PutAccountSetting`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_account_setting(x_amz_target: XAmzTargetPutAccountSettingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutAccountSettingErrorBody]`
- **Error**: `PutAccountSettingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutAccountSettingOrStr` | `amazon_ecr/models/enums/x_amz_target_put_account_setting.py` |
| `PutAccountSettingErrorBody` | `amazon_ecr/errors/put_account_setting_error.py` |

### client.operations.put_image_scanning_configuration

- **Route**: `POST /#PutImageScanningConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_image_scanning_configuration(x_amz_target: XAmzTargetPutImageScanningConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutImageScanningConfigurationErrorBody]`
- **Error**: `PutImageScanningConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutImageScanningConfigurationOrStr` | `amazon_ecr/models/enums/x_amz_target_put_image_scanning_configuration.py` |
| `PutImageScanningConfigurationErrorBody` | `amazon_ecr/errors/put_image_scanning_configuration_error.py` |

### client.operations.put_image_tag_mutability

- **Route**: `POST /#PutImageTagMutability`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_image_tag_mutability(x_amz_target: XAmzTargetPutImageTagMutabilityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutImageTagMutabilityErrorBody]`
- **Error**: `PutImageTagMutabilityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutImageTagMutabilityOrStr` | `amazon_ecr/models/enums/x_amz_target_put_image_tag_mutability.py` |
| `PutImageTagMutabilityErrorBody` | `amazon_ecr/errors/put_image_tag_mutability_error.py` |

### client.operations.put_registry_catalog_data

- **Route**: `POST /#PutRegistryCatalogData`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def put_registry_catalog_data(x_amz_target: XAmzTargetPutRegistryCatalogDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRegistryCatalogDataErrorBody]`
- **Error**: `PutRegistryCatalogDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRegistryCatalogDataOrStr` | `amazon_ecr/models/enums/x_amz_target_put_registry_catalog_data.py` |
| `PutRegistryCatalogDataErrorBody` | `amazon_ecr/errors/put_registry_catalog_data_error.py` |

### client.operations.put_registry_scanning_configuration

- **Route**: `POST /#PutRegistryScanningConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_registry_scanning_configuration(x_amz_target: XAmzTargetPutRegistryScanningConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRegistryScanningConfigurationErrorBody]`
- **Error**: `PutRegistryScanningConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRegistryScanningConfigurationOrStr` | `amazon_ecr/models/enums/x_amz_target_put_registry_scanning_configuration.py` |
| `PutRegistryScanningConfigurationErrorBody` | `amazon_ecr/errors/put_registry_scanning_configuration_error.py` |

### client.operations.put_replication_configuration

- **Route**: `POST /#PutReplicationConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_replication_configuration(x_amz_target: XAmzTargetPutReplicationConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutReplicationConfigurationErrorBody]`
- **Error**: `PutReplicationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutReplicationConfigurationOrStr` | `amazon_ecr/models/enums/x_amz_target_put_replication_configuration.py` |
| `PutReplicationConfigurationErrorBody` | `amazon_ecr/errors/put_replication_configuration_error.py` |

### client.operations.put_repository_catalog_data

- **Route**: `POST /#PutRepositoryCatalogData`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def put_repository_catalog_data(x_amz_target: XAmzTargetPutRepositoryCatalogDataOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRepositoryCatalogDataErrorBody]`
- **Error**: `PutRepositoryCatalogDataErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRepositoryCatalogDataOrStr` | `amazon_ecr/models/enums/x_amz_target_put_repository_catalog_data.py` |
| `PutRepositoryCatalogDataErrorBody` | `amazon_ecr/errors/put_repository_catalog_data_error.py` |

### client.operations.start_image_scan

- **Route**: `POST /#StartImageScan`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_image_scan(x_amz_target: XAmzTargetStartImageScanOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartImageScanErrorBody]`
- **Error**: `StartImageScanErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartImageScanOrStr` | `amazon_ecr/models/enums/x_amz_target_start_image_scan.py` |
| `StartImageScanErrorBody` | `amazon_ecr/errors/start_image_scan_error.py` |

### client.operations.start_lifecycle_policy_preview

- **Route**: `POST /#StartLifecyclePolicyPreview`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_lifecycle_policy_preview(x_amz_target: XAmzTargetStartLifecyclePolicyPreviewOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartLifecyclePolicyPreviewErrorBody]`
- **Error**: `StartLifecyclePolicyPreviewErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartLifecyclePolicyPreviewOrStr` | `amazon_ecr/models/enums/x_amz_target_start_lifecycle_policy_preview.py` |
| `StartLifecyclePolicyPreviewErrorBody` | `amazon_ecr/errors/start_lifecycle_policy_preview_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_ecr/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_ecr/errors/tag_resource_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_ecr/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_ecr/errors/untag_resource_error.py` |

### client.operations.update_image_storage_class

- **Route**: `POST /#UpdateImageStorageClass`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_image_storage_class(x_amz_target: XAmzTargetUpdateImageStorageClassOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateImageStorageClassErrorBody]`
- **Error**: `UpdateImageStorageClassErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateImageStorageClassOrStr` | `amazon_ecr/models/enums/x_amz_target_update_image_storage_class.py` |
| `UpdateImageStorageClassErrorBody` | `amazon_ecr/errors/update_image_storage_class_error.py` |

### client.operations.upload_layer_part

- **Route**: `POST /#UploadLayerPart`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def upload_layer_part(x_amz_target: XAmzTargetUploadLayerPartOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UploadLayerPartErrorBody]`
- **Error**: `UploadLayerPartErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUploadLayerPartOrStr` | `amazon_ecr/models/enums/x_amz_target_upload_layer_part.py` |
| `UploadLayerPartErrorBody` | `amazon_ecr/errors/upload_layer_part_error.py` |

