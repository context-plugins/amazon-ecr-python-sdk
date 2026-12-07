# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonEcrClient](amazon_ecr/client.py)

## AmazonEcrAmazonElasticContainerRegistryEcrApi

> Source: [AmazonEcrAmazonElasticContainerRegistryEcrApi](amazon_ecr/apis/amazon_ecr_amazon_elastic_container_registry_ecr_api.py)

<details>
<summary><code>def batch_get_image(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetImageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets detailed information for an image. Images are specified with either an imageTag or imageDigest. When an image is pulled, the BatchGetImage API is called once to retrieve the image manifest.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_ecr_amazon_elastic_container_registry_ecr_api.with_raw_response.batch_get_image(
    XAmzTarget.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_BATCH_GET_IMAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetImageErrorBody
```

**Async**

```python
result = await async_client.amazon_ecr_amazon_elastic_container_registry_ecr_api.with_raw_response.batch_get_image(
    XAmzTarget.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_BATCH_GET_IMAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_ecr/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [BatchGetImageErrorBody](amazon_ecr/errors/batch_get_image_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetImageErrorBody](amazon_ecr/errors/batch_get_image_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_repository(x_amz_target: XAmzTargetCreateRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateRepositoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a repository. For more information, see Amazon ECR repositories in the Amazon Elastic Container Registry User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_ecr_amazon_elastic_container_registry_ecr_api.with_raw_response.create_repository(
    XAmzTargetCreateRepository.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_CREATE_REPOSITORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRepositoryErrorBody
```

**Async**

```python
result = await async_client.amazon_ecr_amazon_elastic_container_registry_ecr_api.with_raw_response.create_repository(
    XAmzTargetCreateRepository.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_CREATE_REPOSITORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateRepositoryOrStr](amazon_ecr/models/enums/x_amz_target_create_repository.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [CreateRepositoryErrorBody](amazon_ecr/errors/create_repository_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateRepositoryErrorBody](amazon_ecr/errors/create_repository_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_repository(x_amz_target: XAmzTargetDeleteRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRepositoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a repository. If the repository isn't empty, you must either delete the contents of the repository or use the force option to delete the repository and have Amazon ECR delete all of its contents on your behalf.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_ecr_amazon_elastic_container_registry_ecr_api.with_raw_response.delete_repository(
    XAmzTargetDeleteRepository.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_REPOSITORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepositoryErrorBody
```

**Async**

```python
result = await async_client.amazon_ecr_amazon_elastic_container_registry_ecr_api.with_raw_response.delete_repository(
    XAmzTargetDeleteRepository.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_REPOSITORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRepositoryOrStr](amazon_ecr/models/enums/x_amz_target_delete_repository.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DeleteRepositoryErrorBody](amazon_ecr/errors/delete_repository_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRepositoryErrorBody](amazon_ecr/errors/delete_repository_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_repositories(x_amz_target: XAmzTargetDescribeRepositoriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRepositoriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes image repositories in a registry.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_ecr_amazon_elastic_container_registry_ecr_api.with_raw_response.describe_repositories(
    XAmzTargetDescribeRepositories.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_REPOSITORIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRepositoriesErrorBody
```

**Async**

```python
result = await async_client.amazon_ecr_amazon_elastic_container_registry_ecr_api.with_raw_response.describe_repositories(
    XAmzTargetDescribeRepositories.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_REPOSITORIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRepositoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRepositoriesOrStr](amazon_ecr/models/enums/x_amz_target_describe_repositories.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DescribeRepositoriesErrorBody](amazon_ecr/errors/describe_repositories_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRepositoriesErrorBody](amazon_ecr/errors/describe_repositories_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_images(x_amz_target: XAmzTargetListImagesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListImagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the image IDs for the specified repository. You can filter images based on whether or not they are tagged by using the tagStatus filter and specifying either TAGGED, UNTAGGED or ANY. For example, you can filter your results to return only UNTAGGED images and then pipe that result to a BatchDeleteImage operation to delete them. Or, you can filter your results to return only TAGGED images to list all of the tags in your repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_ecr_amazon_elastic_container_registry_ecr_api.with_raw_response.list_images(
    XAmzTargetListImages.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_IMAGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImagesErrorBody
```

**Async**

```python
result = await async_client.amazon_ecr_amazon_elastic_container_registry_ecr_api.with_raw_response.list_images(
    XAmzTargetListImages.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_IMAGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListImagesOrStr](amazon_ecr/models/enums/x_amz_target_list_images.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [ListImagesErrorBody](amazon_ecr/errors/list_images_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListImagesErrorBody](amazon_ecr/errors/list_images_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_image(x_amz_target: XAmzTargetPutImageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutImageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the image manifest and tags associated with an image. When an image is pushed and all new image layers have been uploaded, the PutImage API is called once to create or update the image manifest and the tags associated with the image. This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_ecr_amazon_elastic_container_registry_ecr_api.with_raw_response.put_image(
    XAmzTargetPutImage.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_IMAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutImageErrorBody
```

**Async**

```python
result = await async_client.amazon_ecr_amazon_elastic_container_registry_ecr_api.with_raw_response.put_image(
    XAmzTargetPutImage.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_IMAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutImageOrStr](amazon_ecr/models/enums/x_amz_target_put_image.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [PutImageErrorBody](amazon_ecr/errors/put_image_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutImageErrorBody](amazon_ecr/errors/put_image_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LifecyclePolicy

> Source: [LifecyclePolicy](amazon_ecr/apis/lifecycle_policy.py)

<details>
<summary><code>def delete_lifecycle_policy(x_amz_target: XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteLifecyclePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the lifecycle policy associated with the specified repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policy.with_raw_response.delete_lifecycle_policy(
    XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_LIFECYCLE_POLICY,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policy.with_raw_response.delete_lifecycle_policy(
    XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_LIFECYCLE_POLICY,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApiOrStr](amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_lifecycle_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DeleteLifecyclePolicyErrorBody](amazon_ecr/errors/delete_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteLifecyclePolicyErrorBody](amazon_ecr/errors/delete_lifecycle_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lifecycle_policy(x_amz_target: XAmzTargetGetLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLifecyclePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the lifecycle policy for the specified repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policy.with_raw_response.get_lifecycle_policy(
    XAmzTargetGetLifecyclePolicy.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policy.with_raw_response.get_lifecycle_policy(
    XAmzTargetGetLifecyclePolicy.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLifecyclePolicyOrStr](amazon_ecr/models/enums/x_amz_target_get_lifecycle_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [GetLifecyclePolicyErrorBody](amazon_ecr/errors/get_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLifecyclePolicyErrorBody](amazon_ecr/errors/get_lifecycle_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_lifecycle_policy(x_amz_target: XAmzTargetPutLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutLifecyclePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the lifecycle policy for the specified repository. For more information, see Lifecycle policy template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lifecycle_policy.with_raw_response.put_lifecycle_policy(
    XAmzTargetPutLifecyclePolicy.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLifecyclePolicyErrorBody
```

**Async**

```python
result = await async_client.lifecycle_policy.with_raw_response.put_lifecycle_policy(
    XAmzTargetPutLifecyclePolicy.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_LIFECYCLE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutLifecyclePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutLifecyclePolicyOrStr](amazon_ecr/models/enums/x_amz_target_put_lifecycle_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [PutLifecyclePolicyErrorBody](amazon_ecr/errors/put_lifecycle_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutLifecyclePolicyErrorBody](amazon_ecr/errors/put_lifecycle_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_ecr/apis/operations.py)

<details>
<summary><code>def batch_check_layer_availability(x_amz_target: XAmzTargetBatchCheckLayerAvailabilityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchCheckLayerAvailabilityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks the availability of one or more image layers in a repository. When an image is pushed to a repository, each image layer is checked to verify if it has been uploaded before. If it has been uploaded, then the image layer is skipped. This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_check_layer_availability(
    XAmzTargetBatchCheckLayerAvailability.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_BATCH_CHECK_LAYER_AVAILABILITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchCheckLayerAvailabilityErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_check_layer_availability(
    XAmzTargetBatchCheckLayerAvailability.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_BATCH_CHECK_LAYER_AVAILABILITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchCheckLayerAvailabilityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchCheckLayerAvailabilityOrStr](amazon_ecr/models/enums/x_amz_target_batch_check_layer_availability.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [BatchCheckLayerAvailabilityErrorBody](amazon_ecr/errors/batch_check_layer_availability_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchCheckLayerAvailabilityErrorBody](amazon_ecr/errors/batch_check_layer_availability_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_delete_image(x_amz_target: XAmzTargetBatchDeleteImageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchDeleteImageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a list of specified images within a repository. Images are specified with either an imageTag or imageDigest. You can remove a tag from an image by specifying the image's tag in your request. When you remove the last tag from an image, the image is deleted from your repository. You can completely delete an image (and all of its tags) by specifying the image's digest in your request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_delete_image(
    XAmzTargetBatchDeleteImage.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_BATCH_DELETE_IMAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteImageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_delete_image(
    XAmzTargetBatchDeleteImage.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_BATCH_DELETE_IMAGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDeleteImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchDeleteImageOrStr](amazon_ecr/models/enums/x_amz_target_batch_delete_image.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [BatchDeleteImageErrorBody](amazon_ecr/errors/batch_delete_image_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchDeleteImageErrorBody](amazon_ecr/errors/batch_delete_image_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_repository_scanning_configuration(x_amz_target: XAmzTargetBatchGetRepositoryScanningConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetRepositoryScanningConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the scanning configuration for one or more repositories.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_get_repository_scanning_configuration(
    XAmzTargetBatchGetRepositoryScanningConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_BATCH_GET_REPOSITORY_SCANNING_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetRepositoryScanningConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_get_repository_scanning_configuration(
    XAmzTargetBatchGetRepositoryScanningConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_BATCH_GET_REPOSITORY_SCANNING_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetRepositoryScanningConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetRepositoryScanningConfigurationOrStr](amazon_ecr/models/enums/x_amz_target_batch_get_repository_scanning_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [BatchGetRepositoryScanningConfigurationErrorBody](amazon_ecr/errors/batch_get_repository_scanning_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetRepositoryScanningConfigurationErrorBody](amazon_ecr/errors/batch_get_repository_scanning_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def complete_layer_upload(x_amz_target: XAmzTargetAmazonElasticContainerRegistryOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CompleteLayerUploadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Informs Amazon ECR that the image layer upload has completed for a specified registry, repository name, and upload ID. You can optionally provide a sha256 digest of the image layer for data validation purposes. When an image is pushed, the CompleteLayerUpload API is called once per each new image layer to verify that the upload has completed. This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.complete_layer_upload(
    XAmzTargetAmazonElasticContainerRegistryOperationsApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_COMPLETE_LAYER_UPLOAD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompleteLayerUploadErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.complete_layer_upload(
    XAmzTargetAmazonElasticContainerRegistryOperationsApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_COMPLETE_LAYER_UPLOAD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompleteLayerUploadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonElasticContainerRegistryOperationsApiOrStr](amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [CompleteLayerUploadErrorBody](amazon_ecr/errors/complete_layer_upload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CompleteLayerUploadErrorBody](amazon_ecr/errors/complete_layer_upload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_image_replication_status(x_amz_target: XAmzTargetDescribeImageReplicationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeImageReplicationStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the replication status for a specified image.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_image_replication_status(
    XAmzTargetDescribeImageReplicationStatus.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_IMAGE_REPLICATION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImageReplicationStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_image_replication_status(
    XAmzTargetDescribeImageReplicationStatus.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_IMAGE_REPLICATION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImageReplicationStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeImageReplicationStatusOrStr](amazon_ecr/models/enums/x_amz_target_describe_image_replication_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DescribeImageReplicationStatusErrorBody](amazon_ecr/errors/describe_image_replication_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeImageReplicationStatusErrorBody](amazon_ecr/errors/describe_image_replication_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_image_scan_findings(x_amz_target: XAmzTargetDescribeImageScanFindingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeImageScanFindingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the scan findings for the specified image.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_image_scan_findings(
    XAmzTargetDescribeImageScanFindings.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_IMAGE_SCAN_FINDINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImageScanFindingsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_image_scan_findings(
    XAmzTargetDescribeImageScanFindings.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_IMAGE_SCAN_FINDINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImageScanFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeImageScanFindingsOrStr](amazon_ecr/models/enums/x_amz_target_describe_image_scan_findings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DescribeImageScanFindingsErrorBody](amazon_ecr/errors/describe_image_scan_findings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeImageScanFindingsErrorBody](amazon_ecr/errors/describe_image_scan_findings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_image_signing_status(x_amz_target: XAmzTargetDescribeImageSigningStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeImageSigningStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the signing status for a specified image. If the image matched signing rules that reference different signing profiles, a status is returned for each profile. For more information, see Managed signing in the Amazon Elastic Container Registry User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_image_signing_status(
    XAmzTargetDescribeImageSigningStatus.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_IMAGE_SIGNING_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImageSigningStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_image_signing_status(
    XAmzTargetDescribeImageSigningStatus.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_IMAGE_SIGNING_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImageSigningStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeImageSigningStatusOrStr](amazon_ecr/models/enums/x_amz_target_describe_image_signing_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DescribeImageSigningStatusErrorBody](amazon_ecr/errors/describe_image_signing_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeImageSigningStatusErrorBody](amazon_ecr/errors/describe_image_signing_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_image_tags(x_amz_target: XAmzTargetDescribeImageTagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeImageTagsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the image tag details for a repository in a public registry.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_image_tags(
    XAmzTargetDescribeImageTags.SPENCER_FRONTEND_SERVICE_DESCRIBE_IMAGE_TAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImageTagsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_image_tags(
    XAmzTargetDescribeImageTags.SPENCER_FRONTEND_SERVICE_DESCRIBE_IMAGE_TAGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImageTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeImageTagsOrStr](amazon_ecr/models/enums/x_amz_target_describe_image_tags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DescribeImageTagsErrorBody](amazon_ecr/errors/describe_image_tags_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeImageTagsErrorBody](amazon_ecr/errors/describe_image_tags_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_images(x_amz_target: XAmzTargetDescribeImagesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeImagesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns metadata about the images in a repository. Starting with Docker version 1.9, the Docker client compresses image layers before pushing them to a V2 Docker registry. The output of the docker images command shows the uncompressed image size. Therefore, Docker might return a larger image than the image shown in the Amazon Web Services Management Console. The new version of Amazon ECR Basic Scanning doesn't use the ImageDetail$imageScanFindingsSummary and ImageDetail$imageScanStatus attributes from the API response to return scan results. Use the DescribeImageScanFindings API instead. For more information about Amazon Web Services native basic scanning, see Scan images for software vulnerabilities in Amazon ECR.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_images(
    XAmzTargetDescribeImages.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_IMAGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImagesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_images(
    XAmzTargetDescribeImages.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_IMAGES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeImagesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeImagesOrStr](amazon_ecr/models/enums/x_amz_target_describe_images.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DescribeImagesErrorBody](amazon_ecr/errors/describe_images_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeImagesErrorBody](amazon_ecr/errors/describe_images_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_registries(x_amz_target: XAmzTargetDescribeRegistriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRegistriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details for a public registry.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_registries(
    XAmzTargetDescribeRegistries.SPENCER_FRONTEND_SERVICE_DESCRIBE_REGISTRIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRegistriesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_registries(
    XAmzTargetDescribeRegistries.SPENCER_FRONTEND_SERVICE_DESCRIBE_REGISTRIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRegistriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRegistriesOrStr](amazon_ecr/models/enums/x_amz_target_describe_registries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DescribeRegistriesErrorBody](amazon_ecr/errors/describe_registries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRegistriesErrorBody](amazon_ecr/errors/describe_registries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_registry(x_amz_target: XAmzTargetDescribeRegistryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRegistryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the settings for a registry. The replication configuration for a repository can be created or updated with the PutReplicationConfiguration API action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_registry(
    XAmzTargetDescribeRegistry.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_REGISTRY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRegistryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_registry(
    XAmzTargetDescribeRegistry.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_REGISTRY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRegistryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRegistryOrStr](amazon_ecr/models/enums/x_amz_target_describe_registry.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DescribeRegistryErrorBody](amazon_ecr/errors/describe_registry_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRegistryErrorBody](amazon_ecr/errors/describe_registry_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_replication_backfill_results(x_amz_target: XAmzTargetDescribeReplicationBackfillResultsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeReplicationBackfillResultsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the status, progress, and per-image results for a replication backfill. The backfill to describe is identified by the replicationBackfillId returned by the StartReplicationBackfill operation. The per-image results are available only after the replication backfill reaches a terminal status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_replication_backfill_results(
    XAmzTargetDescribeReplicationBackfillResults.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_REPLICATION_BACKFILL_RESULTS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationBackfillResultsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_replication_backfill_results(
    XAmzTargetDescribeReplicationBackfillResults.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_REPLICATION_BACKFILL_RESULTS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeReplicationBackfillResultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReplicationBackfillResultsOrStr](amazon_ecr/models/enums/x_amz_target_describe_replication_backfill_results.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DescribeReplicationBackfillResultsErrorBody](amazon_ecr/errors/describe_replication_backfill_results_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeReplicationBackfillResultsErrorBody](amazon_ecr/errors/describe_replication_backfill_results_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account_setting(x_amz_target: XAmzTargetGetAccountSettingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAccountSettingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the account setting value for the specified setting name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_account_setting(
    XAmzTargetGetAccountSetting.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_ACCOUNT_SETTING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountSettingErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_account_setting(
    XAmzTargetGetAccountSetting.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_ACCOUNT_SETTING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountSettingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAccountSettingOrStr](amazon_ecr/models/enums/x_amz_target_get_account_setting.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [GetAccountSettingErrorBody](amazon_ecr/errors/get_account_setting_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAccountSettingErrorBody](amazon_ecr/errors/get_account_setting_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_authorization_token(x_amz_target: XAmzTargetGetAuthorizationTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAuthorizationTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an authorization token. An authorization token represents your IAM authentication credentials and can be used to access any Amazon ECR registry that your IAM principal has access to. The authorization token is valid for 12 hours. The authorizationToken returned is a base64 encoded string that can be decoded and used in a docker login command to authenticate to a registry. The CLI offers an get-login-password command that simplifies the login process. For more information, see Registry authentication in the Amazon Elastic Container Registry User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_authorization_token(
    XAmzTargetGetAuthorizationToken.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_AUTHORIZATION_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorizationTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_authorization_token(
    XAmzTargetGetAuthorizationToken.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_AUTHORIZATION_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAuthorizationTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAuthorizationTokenOrStr](amazon_ecr/models/enums/x_amz_target_get_authorization_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [GetAuthorizationTokenErrorBody](amazon_ecr/errors/get_authorization_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAuthorizationTokenErrorBody](amazon_ecr/errors/get_authorization_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_download_url_for_layer(x_amz_target: XAmzTargetGetDownloadUrlForLayerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDownloadUrlForLayerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the pre-signed Amazon S3 download URL corresponding to an image layer. You can only get URLs for image layers that are referenced in an image. When an image is pulled, the GetDownloadUrlForLayer API is called once per image layer that is not already cached. This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_download_url_for_layer(
    XAmzTargetGetDownloadUrlForLayer.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_DOWNLOAD_URL_FOR_LAYER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDownloadUrlForLayerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_download_url_for_layer(
    XAmzTargetGetDownloadUrlForLayer.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_DOWNLOAD_URL_FOR_LAYER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDownloadUrlForLayerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDownloadUrlForLayerOrStr](amazon_ecr/models/enums/x_amz_target_get_download_url_for_layer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [GetDownloadUrlForLayerErrorBody](amazon_ecr/errors/get_download_url_for_layer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDownloadUrlForLayerErrorBody](amazon_ecr/errors/get_download_url_for_layer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lifecycle_policy_preview(x_amz_target: XAmzTargetGetLifecyclePolicyPreviewOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLifecyclePolicyPreviewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the results of the lifecycle policy preview request for the specified repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_lifecycle_policy_preview(
    XAmzTargetGetLifecyclePolicyPreview.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_LIFECYCLE_POLICY_PREVIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLifecyclePolicyPreviewErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_lifecycle_policy_preview(
    XAmzTargetGetLifecyclePolicyPreview.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_LIFECYCLE_POLICY_PREVIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLifecyclePolicyPreviewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLifecyclePolicyPreviewOrStr](amazon_ecr/models/enums/x_amz_target_get_lifecycle_policy_preview.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [GetLifecyclePolicyPreviewErrorBody](amazon_ecr/errors/get_lifecycle_policy_preview_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLifecyclePolicyPreviewErrorBody](amazon_ecr/errors/get_lifecycle_policy_preview_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_registry_catalog_data(x_amz_target: XAmzTargetGetRegistryCatalogDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRegistryCatalogDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves catalog metadata for a public registry.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_registry_catalog_data(
    XAmzTargetGetRegistryCatalogData.SPENCER_FRONTEND_SERVICE_GET_REGISTRY_CATALOG_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRegistryCatalogDataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_registry_catalog_data(
    XAmzTargetGetRegistryCatalogData.SPENCER_FRONTEND_SERVICE_GET_REGISTRY_CATALOG_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRegistryCatalogDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRegistryCatalogDataOrStr](amazon_ecr/models/enums/x_amz_target_get_registry_catalog_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [GetRegistryCatalogDataErrorBody](amazon_ecr/errors/get_registry_catalog_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRegistryCatalogDataErrorBody](amazon_ecr/errors/get_registry_catalog_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_registry_scanning_configuration(x_amz_target: XAmzTargetGetRegistryScanningConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRegistryScanningConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the scanning configuration for a registry.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_registry_scanning_configuration(
    XAmzTargetGetRegistryScanningConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_REGISTRY_SCANNING_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRegistryScanningConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_registry_scanning_configuration(
    XAmzTargetGetRegistryScanningConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_REGISTRY_SCANNING_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRegistryScanningConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRegistryScanningConfigurationOrStr](amazon_ecr/models/enums/x_amz_target_get_registry_scanning_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [GetRegistryScanningConfigurationErrorBody](amazon_ecr/errors/get_registry_scanning_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRegistryScanningConfigurationErrorBody](amazon_ecr/errors/get_registry_scanning_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_repository_catalog_data(x_amz_target: XAmzTargetGetRepositoryCatalogDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRepositoryCatalogDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve catalog metadata for a repository in a public registry. This metadata is displayed publicly in the Amazon ECR Public Gallery.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_repository_catalog_data(
    XAmzTargetGetRepositoryCatalogData.SPENCER_FRONTEND_SERVICE_GET_REPOSITORY_CATALOG_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRepositoryCatalogDataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_repository_catalog_data(
    XAmzTargetGetRepositoryCatalogData.SPENCER_FRONTEND_SERVICE_GET_REPOSITORY_CATALOG_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRepositoryCatalogDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRepositoryCatalogDataOrStr](amazon_ecr/models/enums/x_amz_target_get_repository_catalog_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [GetRepositoryCatalogDataErrorBody](amazon_ecr/errors/get_repository_catalog_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRepositoryCatalogDataErrorBody](amazon_ecr/errors/get_repository_catalog_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def initiate_layer_upload(x_amz_target: XAmzTargetInitiateLayerUploadOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, InitiateLayerUploadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Notifies Amazon ECR that you intend to upload an image layer. When an image is pushed, the InitiateLayerUpload API is called once per image layer that has not already been uploaded. Whether or not an image layer has been uploaded is determined by the BatchCheckLayerAvailability API action. This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.initiate_layer_upload(
    XAmzTargetInitiateLayerUpload.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_INITIATE_LAYER_UPLOAD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InitiateLayerUploadErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.initiate_layer_upload(
    XAmzTargetInitiateLayerUpload.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_INITIATE_LAYER_UPLOAD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InitiateLayerUploadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetInitiateLayerUploadOrStr](amazon_ecr/models/enums/x_amz_target_initiate_layer_upload.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [InitiateLayerUploadErrorBody](amazon_ecr/errors/initiate_layer_upload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[InitiateLayerUploadErrorBody](amazon_ecr/errors/initiate_layer_upload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_image_referrers(x_amz_target: XAmzTargetListImageReferrersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListImageReferrersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the artifacts associated with a specified subject image. The IAM principal invoking this operation must have the ecr:BatchGetImage permission.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_image_referrers(
    XAmzTargetListImageReferrers.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_IMAGE_REFERRERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImageReferrersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_image_referrers(
    XAmzTargetListImageReferrers.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_IMAGE_REFERRERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImageReferrersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListImageReferrersOrStr](amazon_ecr/models/enums/x_amz_target_list_image_referrers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [ListImageReferrersErrorBody](amazon_ecr/errors/list_image_referrers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListImageReferrersErrorBody](amazon_ecr/errors/list_image_referrers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the tags for an Amazon ECR resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_ecr/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_ecr/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_ecr/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_account_setting(x_amz_target: XAmzTargetPutAccountSettingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutAccountSettingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Allows you to change the basic scan type version or registry policy scope.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_account_setting(
    XAmzTargetPutAccountSetting.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_ACCOUNT_SETTING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccountSettingErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_account_setting(
    XAmzTargetPutAccountSetting.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_ACCOUNT_SETTING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAccountSettingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAccountSettingOrStr](amazon_ecr/models/enums/x_amz_target_put_account_setting.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [PutAccountSettingErrorBody](amazon_ecr/errors/put_account_setting_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutAccountSettingErrorBody](amazon_ecr/errors/put_account_setting_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_image_scanning_configuration(x_amz_target: XAmzTargetPutImageScanningConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutImageScanningConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The PutImageScanningConfiguration API is being deprecated, in favor of specifying the image scanning configuration at the registry level. For more information, see PutRegistryScanningConfiguration. Updates the image scanning configuration for the specified repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_image_scanning_configuration(
    XAmzTargetPutImageScanningConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_IMAGE_SCANNING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutImageScanningConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_image_scanning_configuration(
    XAmzTargetPutImageScanningConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_IMAGE_SCANNING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutImageScanningConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutImageScanningConfigurationOrStr](amazon_ecr/models/enums/x_amz_target_put_image_scanning_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [PutImageScanningConfigurationErrorBody](amazon_ecr/errors/put_image_scanning_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutImageScanningConfigurationErrorBody](amazon_ecr/errors/put_image_scanning_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_image_tag_mutability(x_amz_target: XAmzTargetPutImageTagMutabilityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutImageTagMutabilityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the image tag mutability settings for the specified repository. For more information, see Image tag mutability in the Amazon Elastic Container Registry User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_image_tag_mutability(
    XAmzTargetPutImageTagMutability.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_IMAGE_TAG_MUTABILITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutImageTagMutabilityErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_image_tag_mutability(
    XAmzTargetPutImageTagMutability.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_IMAGE_TAG_MUTABILITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutImageTagMutabilityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutImageTagMutabilityOrStr](amazon_ecr/models/enums/x_amz_target_put_image_tag_mutability.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [PutImageTagMutabilityErrorBody](amazon_ecr/errors/put_image_tag_mutability_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutImageTagMutabilityErrorBody](amazon_ecr/errors/put_image_tag_mutability_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_registry_catalog_data(x_amz_target: XAmzTargetPutRegistryCatalogDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRegistryCatalogDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create or update the catalog data for a public registry.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_registry_catalog_data(
    XAmzTargetPutRegistryCatalogData.SPENCER_FRONTEND_SERVICE_PUT_REGISTRY_CATALOG_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRegistryCatalogDataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_registry_catalog_data(
    XAmzTargetPutRegistryCatalogData.SPENCER_FRONTEND_SERVICE_PUT_REGISTRY_CATALOG_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRegistryCatalogDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRegistryCatalogDataOrStr](amazon_ecr/models/enums/x_amz_target_put_registry_catalog_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [PutRegistryCatalogDataErrorBody](amazon_ecr/errors/put_registry_catalog_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRegistryCatalogDataErrorBody](amazon_ecr/errors/put_registry_catalog_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_registry_scanning_configuration(x_amz_target: XAmzTargetPutRegistryScanningConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRegistryScanningConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the scanning configuration for your private registry.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_registry_scanning_configuration(
    XAmzTargetPutRegistryScanningConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_REGISTRY_SCANNING_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRegistryScanningConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_registry_scanning_configuration(
    XAmzTargetPutRegistryScanningConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_REGISTRY_SCANNING_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRegistryScanningConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRegistryScanningConfigurationOrStr](amazon_ecr/models/enums/x_amz_target_put_registry_scanning_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [PutRegistryScanningConfigurationErrorBody](amazon_ecr/errors/put_registry_scanning_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRegistryScanningConfigurationErrorBody](amazon_ecr/errors/put_registry_scanning_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_replication_configuration(x_amz_target: XAmzTargetPutReplicationConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutReplicationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the replication configuration for a registry. The existing replication configuration for a repository can be retrieved with the DescribeRegistry API action. The first time the PutReplicationConfiguration API is called, a service-linked IAM role is created in your account for the replication process. For more information, see Using service-linked roles for Amazon ECR in the Amazon Elastic Container Registry User Guide. For more information on the custom role for replication, see Creating an IAM role for replication. When configuring cross-account replication, the destination account must grant the source account permission to replicate. This permission is controlled using a registry permissions policy. For more information, see PutRegistryPolicy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_replication_configuration(
    XAmzTargetPutReplicationConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_REPLICATION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutReplicationConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_replication_configuration(
    XAmzTargetPutReplicationConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_REPLICATION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutReplicationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutReplicationConfigurationOrStr](amazon_ecr/models/enums/x_amz_target_put_replication_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [PutReplicationConfigurationErrorBody](amazon_ecr/errors/put_replication_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutReplicationConfigurationErrorBody](amazon_ecr/errors/put_replication_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_repository_catalog_data(x_amz_target: XAmzTargetPutRepositoryCatalogDataOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRepositoryCatalogDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the catalog data for a repository in a public registry.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_repository_catalog_data(
    XAmzTargetPutRepositoryCatalogData.SPENCER_FRONTEND_SERVICE_PUT_REPOSITORY_CATALOG_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRepositoryCatalogDataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_repository_catalog_data(
    XAmzTargetPutRepositoryCatalogData.SPENCER_FRONTEND_SERVICE_PUT_REPOSITORY_CATALOG_DATA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRepositoryCatalogDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRepositoryCatalogDataOrStr](amazon_ecr/models/enums/x_amz_target_put_repository_catalog_data.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [PutRepositoryCatalogDataErrorBody](amazon_ecr/errors/put_repository_catalog_data_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRepositoryCatalogDataErrorBody](amazon_ecr/errors/put_repository_catalog_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_image_scan(x_amz_target: XAmzTargetStartImageScanOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartImageScanErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a basic image vulnerability scan. A basic image scan can only be started once per 24 hours on an individual image. This limit includes if an image was scanned on initial push. You can start up to 100,000 basic scans per 24 hours. This limit includes both scans on initial push and scans initiated by the StartImageScan API. For more information, see Basic scanning in the Amazon Elastic Container Registry User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_image_scan(
    XAmzTargetStartImageScan.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_START_IMAGE_SCAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartImageScanErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_image_scan(
    XAmzTargetStartImageScan.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_START_IMAGE_SCAN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartImageScanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartImageScanOrStr](amazon_ecr/models/enums/x_amz_target_start_image_scan.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [StartImageScanErrorBody](amazon_ecr/errors/start_image_scan_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartImageScanErrorBody](amazon_ecr/errors/start_image_scan_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_lifecycle_policy_preview(x_amz_target: XAmzTargetStartLifecyclePolicyPreviewOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartLifecyclePolicyPreviewErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a preview of a lifecycle policy for the specified repository. This allows you to see the results before associating the lifecycle policy with the repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_lifecycle_policy_preview(
    XAmzTargetStartLifecyclePolicyPreview.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_START_LIFECYCLE_POLICY_PREVIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartLifecyclePolicyPreviewErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_lifecycle_policy_preview(
    XAmzTargetStartLifecyclePolicyPreview.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_START_LIFECYCLE_POLICY_PREVIEW
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartLifecyclePolicyPreviewErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartLifecyclePolicyPreviewOrStr](amazon_ecr/models/enums/x_amz_target_start_lifecycle_policy_preview.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [StartLifecyclePolicyPreviewErrorBody](amazon_ecr/errors/start_lifecycle_policy_preview_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartLifecyclePolicyPreviewErrorBody](amazon_ecr/errors/start_lifecycle_policy_preview_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds specified tags to a resource with the specified ARN. Existing tags on a resource are not changed if they are not specified in the request parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource(
    XAmzTargetTagResource.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_ecr/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [TagResourceErrorBody](amazon_ecr/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_ecr/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes specified tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_ecr/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_ecr/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_ecr/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_image_storage_class(x_amz_target: XAmzTargetUpdateImageStorageClassOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateImageStorageClassErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Transitions an image between storage classes. You can transition images from Amazon ECR standard storage class to Amazon ECR archival storage class for long-term storage, or restore archived images back to Amazon ECR standard.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_image_storage_class(
    XAmzTargetUpdateImageStorageClass.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UPDATE_IMAGE_STORAGE_CLASS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateImageStorageClassErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_image_storage_class(
    XAmzTargetUpdateImageStorageClass.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UPDATE_IMAGE_STORAGE_CLASS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateImageStorageClassErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateImageStorageClassOrStr](amazon_ecr/models/enums/x_amz_target_update_image_storage_class.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [UpdateImageStorageClassErrorBody](amazon_ecr/errors/update_image_storage_class_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateImageStorageClassErrorBody](amazon_ecr/errors/update_image_storage_class_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upload_layer_part(x_amz_target: XAmzTargetUploadLayerPartOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UploadLayerPartErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Uploads an image layer part to Amazon ECR. When an image is pushed, each new image layer is uploaded in parts. The maximum size of each image layer part can be 20971520 bytes (or about 20MB). The UploadLayerPart API is called once per each new image layer part. This operation is used by the Amazon ECR proxy and is not generally used by customers for pulling and pushing images. In most cases, you should use the docker CLI to pull, tag, and push images.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.upload_layer_part(
    XAmzTargetUploadLayerPart.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UPLOAD_LAYER_PART
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadLayerPartErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.upload_layer_part(
    XAmzTargetUploadLayerPart.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UPLOAD_LAYER_PART
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UploadLayerPartErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUploadLayerPartOrStr](amazon_ecr/models/enums/x_amz_target_upload_layer_part.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [UploadLayerPartErrorBody](amazon_ecr/errors/upload_layer_part_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UploadLayerPartErrorBody](amazon_ecr/errors/upload_layer_part_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PullThroughCacheRuleApi

> Source: [PullThroughCacheRuleApi](amazon_ecr/apis/pull_through_cache_rule_api.py)

<details>
<summary><code>def create_pull_through_cache_rule(x_amz_target: XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePullThroughCacheRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a pull through cache rule. A pull through cache rule provides a way to cache images from an upstream registry source in your Amazon ECR private registry. For more information, see Using pull through cache rules in the Amazon Elastic Container Registry User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pull_through_cache_rule_api.with_raw_response.create_pull_through_cache_rule(
    XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_CREATE_PULL_THROUGH_CACHE_RULE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePullThroughCacheRuleErrorBody
```

**Async**

```python
result = await async_client.pull_through_cache_rule_api.with_raw_response.create_pull_through_cache_rule(
    XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_CREATE_PULL_THROUGH_CACHE_RULE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePullThroughCacheRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApiOrStr](amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_pull_through_cache_rule_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [CreatePullThroughCacheRuleErrorBody](amazon_ecr/errors/create_pull_through_cache_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePullThroughCacheRuleErrorBody](amazon_ecr/errors/create_pull_through_cache_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_pull_through_cache_rule(x_amz_target: XAmzTargetDeletePullThroughCacheRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePullThroughCacheRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a pull through cache rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pull_through_cache_rule_api.with_raw_response.delete_pull_through_cache_rule(
    XAmzTargetDeletePullThroughCacheRule.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_PULL_THROUGH_CACHE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePullThroughCacheRuleErrorBody
```

**Async**

```python
result = await async_client.pull_through_cache_rule_api.with_raw_response.delete_pull_through_cache_rule(
    XAmzTargetDeletePullThroughCacheRule.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_PULL_THROUGH_CACHE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePullThroughCacheRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeletePullThroughCacheRuleOrStr](amazon_ecr/models/enums/x_amz_target_delete_pull_through_cache_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DeletePullThroughCacheRuleErrorBody](amazon_ecr/errors/delete_pull_through_cache_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePullThroughCacheRuleErrorBody](amazon_ecr/errors/delete_pull_through_cache_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_pull_through_cache_rules(x_amz_target: XAmzTargetDescribePullThroughCacheRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribePullThroughCacheRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the pull through cache rules for a registry.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pull_through_cache_rule_api.with_raw_response.describe_pull_through_cache_rules(
    XAmzTargetDescribePullThroughCacheRules.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_PULL_THROUGH_CACHE_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePullThroughCacheRulesErrorBody
```

**Async**

```python
result = await async_client.pull_through_cache_rule_api.with_raw_response.describe_pull_through_cache_rules(
    XAmzTargetDescribePullThroughCacheRules.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_PULL_THROUGH_CACHE_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePullThroughCacheRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePullThroughCacheRulesOrStr](amazon_ecr/models/enums/x_amz_target_describe_pull_through_cache_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DescribePullThroughCacheRulesErrorBody](amazon_ecr/errors/describe_pull_through_cache_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribePullThroughCacheRulesErrorBody](amazon_ecr/errors/describe_pull_through_cache_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_pull_through_cache_rule(x_amz_target: XAmzTargetUpdatePullThroughCacheRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdatePullThroughCacheRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing pull through cache rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pull_through_cache_rule_api.with_raw_response.update_pull_through_cache_rule(
    XAmzTargetUpdatePullThroughCacheRule.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UPDATE_PULL_THROUGH_CACHE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePullThroughCacheRuleErrorBody
```

**Async**

```python
result = await async_client.pull_through_cache_rule_api.with_raw_response.update_pull_through_cache_rule(
    XAmzTargetUpdatePullThroughCacheRule.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UPDATE_PULL_THROUGH_CACHE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePullThroughCacheRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePullThroughCacheRuleOrStr](amazon_ecr/models/enums/x_amz_target_update_pull_through_cache_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [UpdatePullThroughCacheRuleErrorBody](amazon_ecr/errors/update_pull_through_cache_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdatePullThroughCacheRuleErrorBody](amazon_ecr/errors/update_pull_through_cache_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def validate_pull_through_cache_rule(x_amz_target: XAmzTargetValidatePullThroughCacheRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ValidatePullThroughCacheRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Validates an existing pull through cache rule for an upstream registry that requires authentication. This will retrieve the contents of the Amazon Web Services Secrets Manager secret, verify the syntax, and then validate that authentication to the upstream registry is successful.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pull_through_cache_rule_api.with_raw_response.validate_pull_through_cache_rule(
    XAmzTargetValidatePullThroughCacheRule.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_VALIDATE_PULL_THROUGH_CACHE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidatePullThroughCacheRuleErrorBody
```

**Async**

```python
result = await async_client.pull_through_cache_rule_api.with_raw_response.validate_pull_through_cache_rule(
    XAmzTargetValidatePullThroughCacheRule.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_VALIDATE_PULL_THROUGH_CACHE_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidatePullThroughCacheRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetValidatePullThroughCacheRuleOrStr](amazon_ecr/models/enums/x_amz_target_validate_pull_through_cache_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [ValidatePullThroughCacheRuleErrorBody](amazon_ecr/errors/validate_pull_through_cache_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ValidatePullThroughCacheRuleErrorBody](amazon_ecr/errors/validate_pull_through_cache_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PullTimeUpdateExclusion

> Source: [PullTimeUpdateExclusion](amazon_ecr/apis/pull_time_update_exclusion.py)

<details>
<summary><code>def deregister_pull_time_update_exclusion(x_amz_target: XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeregisterPullTimeUpdateExclusionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a principal from the pull time update exclusion list for a registry. Once removed, Amazon ECR will resume updating the pull time if the specified principal pulls an image.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pull_time_update_exclusion.with_raw_response.deregister_pull_time_update_exclusion(
    XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DEREGISTER_PULL_TIME_UPDATE_EXCLUSION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterPullTimeUpdateExclusionErrorBody
```

**Async**

```python
result = await async_client.pull_time_update_exclusion.with_raw_response.deregister_pull_time_update_exclusion(
    XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DEREGISTER_PULL_TIME_UPDATE_EXCLUSION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeregisterPullTimeUpdateExclusionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonElasticContainerRegistryPullTimeUpdateExclusionApiOrStr](amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_pull_time_update_exclusion_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DeregisterPullTimeUpdateExclusionErrorBody](amazon_ecr/errors/deregister_pull_time_update_exclusion_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeregisterPullTimeUpdateExclusionErrorBody](amazon_ecr/errors/deregister_pull_time_update_exclusion_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pull_time_update_exclusions(x_amz_target: XAmzTargetListPullTimeUpdateExclusionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPullTimeUpdateExclusionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the IAM principals that are excluded from having their image pull times recorded.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pull_time_update_exclusion.with_raw_response.list_pull_time_update_exclusions(
    XAmzTargetListPullTimeUpdateExclusions.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_PULL_TIME_UPDATE_EXCLUSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPullTimeUpdateExclusionsErrorBody
```

**Async**

```python
result = await async_client.pull_time_update_exclusion.with_raw_response.list_pull_time_update_exclusions(
    XAmzTargetListPullTimeUpdateExclusions.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_PULL_TIME_UPDATE_EXCLUSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPullTimeUpdateExclusionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPullTimeUpdateExclusionsOrStr](amazon_ecr/models/enums/x_amz_target_list_pull_time_update_exclusions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [ListPullTimeUpdateExclusionsErrorBody](amazon_ecr/errors/list_pull_time_update_exclusions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPullTimeUpdateExclusionsErrorBody](amazon_ecr/errors/list_pull_time_update_exclusions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_pull_time_update_exclusion(x_amz_target: XAmzTargetRegisterPullTimeUpdateExclusionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RegisterPullTimeUpdateExclusionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an IAM principal to the pull time update exclusion list for a registry. Amazon ECR will not record the pull time if an excluded principal pulls an image.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pull_time_update_exclusion.with_raw_response.register_pull_time_update_exclusion(
    XAmzTargetRegisterPullTimeUpdateExclusion.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_REGISTER_PULL_TIME_UPDATE_EXCLUSION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterPullTimeUpdateExclusionErrorBody
```

**Async**

```python
result = await async_client.pull_time_update_exclusion.with_raw_response.register_pull_time_update_exclusion(
    XAmzTargetRegisterPullTimeUpdateExclusion.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_REGISTER_PULL_TIME_UPDATE_EXCLUSION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterPullTimeUpdateExclusionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterPullTimeUpdateExclusionOrStr](amazon_ecr/models/enums/x_amz_target_register_pull_time_update_exclusion.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [RegisterPullTimeUpdateExclusionErrorBody](amazon_ecr/errors/register_pull_time_update_exclusion_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RegisterPullTimeUpdateExclusionErrorBody](amazon_ecr/errors/register_pull_time_update_exclusion_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RegistryPolicy

> Source: [RegistryPolicy](amazon_ecr/apis/registry_policy.py)

<details>
<summary><code>def delete_registry_policy(x_amz_target: XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRegistryPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the registry permissions policy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.registry_policy.with_raw_response.delete_registry_policy(
    XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_REGISTRY_POLICY,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRegistryPolicyErrorBody
```

**Async**

```python
result = await async_client.registry_policy.with_raw_response.delete_registry_policy(
    XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_REGISTRY_POLICY,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRegistryPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApiOrStr](amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_registry_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DeleteRegistryPolicyErrorBody](amazon_ecr/errors/delete_registry_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRegistryPolicyErrorBody](amazon_ecr/errors/delete_registry_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_registry_policy(x_amz_target: XAmzTargetGetRegistryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRegistryPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the permissions policy for a registry.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.registry_policy.with_raw_response.get_registry_policy(
    XAmzTargetGetRegistryPolicy.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_REGISTRY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRegistryPolicyErrorBody
```

**Async**

```python
result = await async_client.registry_policy.with_raw_response.get_registry_policy(
    XAmzTargetGetRegistryPolicy.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_REGISTRY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRegistryPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRegistryPolicyOrStr](amazon_ecr/models/enums/x_amz_target_get_registry_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [GetRegistryPolicyErrorBody](amazon_ecr/errors/get_registry_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRegistryPolicyErrorBody](amazon_ecr/errors/get_registry_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_registry_policy(x_amz_target: XAmzTargetPutRegistryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRegistryPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the permissions policy for your registry. A registry policy is used to specify permissions for another Amazon Web Services account and is used when configuring cross-account replication. For more information, see Registry permissions in the Amazon Elastic Container Registry User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.registry_policy.with_raw_response.put_registry_policy(
    XAmzTargetPutRegistryPolicy.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_REGISTRY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRegistryPolicyErrorBody
```

**Async**

```python
result = await async_client.registry_policy.with_raw_response.put_registry_policy(
    XAmzTargetPutRegistryPolicy.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_REGISTRY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRegistryPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRegistryPolicyOrStr](amazon_ecr/models/enums/x_amz_target_put_registry_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [PutRegistryPolicyErrorBody](amazon_ecr/errors/put_registry_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRegistryPolicyErrorBody](amazon_ecr/errors/put_registry_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ReplicationBackfill

> Source: [ReplicationBackfill](amazon_ecr/apis/replication_backfill.py)

<details>
<summary><code>def list_replication_backfills(x_amz_target: XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListReplicationBackfillsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the replication backfills for a registry, including their status and progress. Replication backfills that have reached a terminal status are retained for 90 days after they end, after which they are no longer returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_backfill.with_raw_response.list_replication_backfills(
    XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_REPLICATION_BACKFILLS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReplicationBackfillsErrorBody
```

**Async**

```python
result = await async_client.replication_backfill.with_raw_response.list_replication_backfills(
    XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_LIST_REPLICATION_BACKFILLS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListReplicationBackfillsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonElasticContainerRegistryReplicationBackfillApiOrStr](amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_replication_backfill_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [ListReplicationBackfillsErrorBody](amazon_ecr/errors/list_replication_backfills_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListReplicationBackfillsErrorBody](amazon_ecr/errors/list_replication_backfills_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_replication_backfill(x_amz_target: XAmzTargetStartReplicationBackfillOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartReplicationBackfillErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a replication backfill for a registry. A replication backfill replicates a registry's existing images that match its replication configuration to the specified destination. Use the DescribeReplicationBackfillResults operation to monitor the progress of a replication backfill, and to retrieve its per-image results after it reaches a terminal status. The destination must already be configured in the registry's replication configuration. Only one replication backfill can be in progress for a given destination Region at a time. Starting a replication backfill for a destination Region that already has one in progress fails with a ReplicationBackfillInProgressException. In addition, a registry can have at most 10 replication backfills in progress at once. Starting a replication backfill that would exceed this limit fails with a LimitExceededException.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_backfill.with_raw_response.start_replication_backfill(
    XAmzTargetStartReplicationBackfill.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_START_REPLICATION_BACKFILL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplicationBackfillErrorBody
```

**Async**

```python
result = await async_client.replication_backfill.with_raw_response.start_replication_backfill(
    XAmzTargetStartReplicationBackfill.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_START_REPLICATION_BACKFILL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartReplicationBackfillErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartReplicationBackfillOrStr](amazon_ecr/models/enums/x_amz_target_start_replication_backfill.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [StartReplicationBackfillErrorBody](amazon_ecr/errors/start_replication_backfill_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartReplicationBackfillErrorBody](amazon_ecr/errors/start_replication_backfill_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_replication_backfill(x_amz_target: XAmzTargetStopReplicationBackfillOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopReplicationBackfillErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops an in progress replication backfill for a registry. The backfill to stop is identified by the replicationBackfillId returned by the StartReplicationBackfill operation. Images that have already been replicated are not affected, and replications that are already in progress continue to completion.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.replication_backfill.with_raw_response.stop_replication_backfill(
    XAmzTargetStopReplicationBackfill.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_STOP_REPLICATION_BACKFILL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopReplicationBackfillErrorBody
```

**Async**

```python
result = await async_client.replication_backfill.with_raw_response.stop_replication_backfill(
    XAmzTargetStopReplicationBackfill.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_STOP_REPLICATION_BACKFILL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopReplicationBackfillErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopReplicationBackfillOrStr](amazon_ecr/models/enums/x_amz_target_stop_replication_backfill.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [StopReplicationBackfillErrorBody](amazon_ecr/errors/stop_replication_backfill_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopReplicationBackfillErrorBody](amazon_ecr/errors/stop_replication_backfill_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RepositoryCreationTemplateApi

> Source: [RepositoryCreationTemplateApi](amazon_ecr/apis/repository_creation_template_api.py)

<details>
<summary><code>def create_repository_creation_template(x_amz_target: XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateRepositoryCreationTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a repository creation template. This template is used to define the settings for repositories created by Amazon ECR on your behalf. For example, repositories created through pull through cache actions. For more information, see Private repository creation templates in the Amazon Elastic Container Registry User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository_creation_template_api.with_raw_response.create_repository_creation_template(
    XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_CREATE_REPOSITORY_CREATION_TEMPLATE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRepositoryCreationTemplateErrorBody
```

**Async**

```python
result = await async_client.repository_creation_template_api.with_raw_response.create_repository_creation_template(
    XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_CREATE_REPOSITORY_CREATION_TEMPLATE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRepositoryCreationTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonElasticContainerRegistryRepositoryCreationTemplateApiOrStr](amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_repository_creation_template_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [CreateRepositoryCreationTemplateErrorBody](amazon_ecr/errors/create_repository_creation_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateRepositoryCreationTemplateErrorBody](amazon_ecr/errors/create_repository_creation_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_repository_creation_template(x_amz_target: XAmzTargetDeleteRepositoryCreationTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRepositoryCreationTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a repository creation template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository_creation_template_api.with_raw_response.delete_repository_creation_template(
    XAmzTargetDeleteRepositoryCreationTemplate.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_REPOSITORY_CREATION_TEMPLATE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepositoryCreationTemplateErrorBody
```

**Async**

```python
result = await async_client.repository_creation_template_api.with_raw_response.delete_repository_creation_template(
    XAmzTargetDeleteRepositoryCreationTemplate.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_REPOSITORY_CREATION_TEMPLATE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepositoryCreationTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRepositoryCreationTemplateOrStr](amazon_ecr/models/enums/x_amz_target_delete_repository_creation_template.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DeleteRepositoryCreationTemplateErrorBody](amazon_ecr/errors/delete_repository_creation_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRepositoryCreationTemplateErrorBody](amazon_ecr/errors/delete_repository_creation_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_repository_creation_templates(x_amz_target: XAmzTargetDescribeRepositoryCreationTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRepositoryCreationTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details about the repository creation templates in a registry. The prefixes request parameter can be used to return the details for a specific repository creation template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository_creation_template_api.with_raw_response.describe_repository_creation_templates(
    XAmzTargetDescribeRepositoryCreationTemplates.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_REPOSITORY_CREATION_TEMPLATES,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRepositoryCreationTemplatesErrorBody
```

**Async**

```python
result = await async_client.repository_creation_template_api.with_raw_response.describe_repository_creation_templates(
    XAmzTargetDescribeRepositoryCreationTemplates.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DESCRIBE_REPOSITORY_CREATION_TEMPLATES,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRepositoryCreationTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRepositoryCreationTemplatesOrStr](amazon_ecr/models/enums/x_amz_target_describe_repository_creation_templates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DescribeRepositoryCreationTemplatesErrorBody](amazon_ecr/errors/describe_repository_creation_templates_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRepositoryCreationTemplatesErrorBody](amazon_ecr/errors/describe_repository_creation_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_repository_creation_template(x_amz_target: XAmzTargetUpdateRepositoryCreationTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateRepositoryCreationTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing repository creation template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository_creation_template_api.with_raw_response.update_repository_creation_template(
    XAmzTargetUpdateRepositoryCreationTemplate.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UPDATE_REPOSITORY_CREATION_TEMPLATE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRepositoryCreationTemplateErrorBody
```

**Async**

```python
result = await async_client.repository_creation_template_api.with_raw_response.update_repository_creation_template(
    XAmzTargetUpdateRepositoryCreationTemplate.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_UPDATE_REPOSITORY_CREATION_TEMPLATE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRepositoryCreationTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRepositoryCreationTemplateOrStr](amazon_ecr/models/enums/x_amz_target_update_repository_creation_template.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [UpdateRepositoryCreationTemplateErrorBody](amazon_ecr/errors/update_repository_creation_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateRepositoryCreationTemplateErrorBody](amazon_ecr/errors/update_repository_creation_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RepositoryPolicy

> Source: [RepositoryPolicy](amazon_ecr/apis/repository_policy.py)

<details>
<summary><code>def delete_repository_policy(x_amz_target: XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRepositoryPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the repository policy associated with the specified repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository_policy.with_raw_response.delete_repository_policy(
    XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_REPOSITORY_POLICY,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepositoryPolicyErrorBody
```

**Async**

```python
result = await async_client.repository_policy.with_raw_response.delete_repository_policy(
    XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_REPOSITORY_POLICY,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRepositoryPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonElasticContainerRegistryRepositoryPolicyApiOrStr](amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_repository_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DeleteRepositoryPolicyErrorBody](amazon_ecr/errors/delete_repository_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRepositoryPolicyErrorBody](amazon_ecr/errors/delete_repository_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_repository_policy(x_amz_target: XAmzTargetGetRepositoryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRepositoryPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the repository policy for the specified repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository_policy.with_raw_response.get_repository_policy(
    XAmzTargetGetRepositoryPolicy.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_REPOSITORY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRepositoryPolicyErrorBody
```

**Async**

```python
result = await async_client.repository_policy.with_raw_response.get_repository_policy(
    XAmzTargetGetRepositoryPolicy.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_REPOSITORY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRepositoryPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRepositoryPolicyOrStr](amazon_ecr/models/enums/x_amz_target_get_repository_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [GetRepositoryPolicyErrorBody](amazon_ecr/errors/get_repository_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRepositoryPolicyErrorBody](amazon_ecr/errors/get_repository_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_repository_policy(x_amz_target: XAmzTargetSetRepositoryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetRepositoryPolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Applies a repository policy to the specified repository to control access permissions. For more information, see Amazon ECR Repository policies in the Amazon Elastic Container Registry User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.repository_policy.with_raw_response.set_repository_policy(
    XAmzTargetSetRepositoryPolicy.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_SET_REPOSITORY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetRepositoryPolicyErrorBody
```

**Async**

```python
result = await async_client.repository_policy.with_raw_response.set_repository_policy(
    XAmzTargetSetRepositoryPolicy.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_SET_REPOSITORY_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetRepositoryPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetRepositoryPolicyOrStr](amazon_ecr/models/enums/x_amz_target_set_repository_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [SetRepositoryPolicyErrorBody](amazon_ecr/errors/set_repository_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetRepositoryPolicyErrorBody](amazon_ecr/errors/set_repository_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SigningConfigurationApi

> Source: [SigningConfigurationApi](amazon_ecr/apis/signing_configuration_api.py)

<details>
<summary><code>def delete_signing_configuration(x_amz_target: XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteSigningConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the registry's signing configuration. Images pushed after deletion of the signing configuration will no longer be automatically signed. For more information, see Managed signing in the Amazon Elastic Container Registry User Guide. Deleting the signing configuration does not affect existing image signatures.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signing_configuration_api.with_raw_response.delete_signing_configuration(
    XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_SIGNING_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSigningConfigurationErrorBody
```

**Async**

```python
result = await async_client.signing_configuration_api.with_raw_response.delete_signing_configuration(
    XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApi.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_DELETE_SIGNING_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSigningConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApiOrStr](amazon_ecr/models/enums/x_amz_target_amazon_elastic_container_registry_signing_configuration_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [DeleteSigningConfigurationErrorBody](amazon_ecr/errors/delete_signing_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteSigningConfigurationErrorBody](amazon_ecr/errors/delete_signing_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_signing_configuration(x_amz_target: XAmzTargetGetSigningConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSigningConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the registry's signing configuration, which defines rules for automatically signing images using Amazon Web Services Signer. For more information, see Managed signing in the Amazon Elastic Container Registry User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signing_configuration_api.with_raw_response.get_signing_configuration(
    XAmzTargetGetSigningConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_SIGNING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSigningConfigurationErrorBody
```

**Async**

```python
result = await async_client.signing_configuration_api.with_raw_response.get_signing_configuration(
    XAmzTargetGetSigningConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_GET_SIGNING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSigningConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSigningConfigurationOrStr](amazon_ecr/models/enums/x_amz_target_get_signing_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [GetSigningConfigurationErrorBody](amazon_ecr/errors/get_signing_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSigningConfigurationErrorBody](amazon_ecr/errors/get_signing_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_signing_configuration(x_amz_target: XAmzTargetPutSigningConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutSigningConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the registry's signing configuration, which defines rules for automatically signing images with Amazon Web Services Signer. For more information, see Managed signing in the Amazon Elastic Container Registry User Guide. To successfully generate a signature, the IAM principal pushing images must have permission to sign payloads with the Amazon Web Services Signer signing profile referenced in the signing configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.signing_configuration_api.with_raw_response.put_signing_configuration(
    XAmzTargetPutSigningConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_SIGNING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutSigningConfigurationErrorBody
```

**Async**

```python
result = await async_client.signing_configuration_api.with_raw_response.put_signing_configuration(
    XAmzTargetPutSigningConfiguration.AMAZON_EC2_CONTAINER_REGISTRY_V20150921_PUT_SIGNING_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutSigningConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutSigningConfigurationOrStr](amazon_ecr/models/enums/x_amz_target_put_signing_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_ecr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_ecr/core/results.py)&#91;None, [PutSigningConfigurationErrorBody](amazon_ecr/errors/put_signing_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutSigningConfigurationErrorBody](amazon_ecr/errors/put_signing_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_ecr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_ecr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

