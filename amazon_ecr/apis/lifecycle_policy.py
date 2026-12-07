from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.delete_lifecycle_policy_error import DeleteLifecyclePolicyErrorBody, delete_lifecycle_policy_error_mapper
from ..errors.get_lifecycle_policy_error import GetLifecyclePolicyErrorBody, get_lifecycle_policy_error_mapper
from ..errors.put_lifecycle_policy_error import PutLifecyclePolicyErrorBody, put_lifecycle_policy_error_mapper
from ..models.enums.x_amz_target_amazon_elastic_container_registry_lifecycle_policy_api import (
    XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApiOrStr,
)
from ..models.enums.x_amz_target_get_lifecycle_policy import XAmzTargetGetLifecyclePolicyOrStr
from ..models.enums.x_amz_target_put_lifecycle_policy import XAmzTargetPutLifecyclePolicyOrStr
from ..server.server import Server


class LifecyclePolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LifecyclePolicyWithRawResponse(client, server, auth)

    def delete_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the lifecycle policy associated with the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LifecyclePolicyNotFoundException; RepositoryNotFoundException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_lifecycle_policy(x_amz_target, request_options=request_options))

    def get_lifecycle_policy(
        self, x_amz_target: XAmzTargetGetLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the lifecycle policy for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LifecyclePolicyNotFoundException; RepositoryNotFoundException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_lifecycle_policy(x_amz_target, request_options=request_options))

    def put_lifecycle_policy(
        self, x_amz_target: XAmzTargetPutLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates the lifecycle policy for the specified repository. For more information, see Lifecycle
        policy template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_lifecycle_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> LifecyclePolicyWithRawResponse:
        return self._with_raw_response


class AsyncLifecyclePolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLifecyclePolicyWithRawResponse(client, server, auth)

    async def delete_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the lifecycle policy associated with the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LifecyclePolicyNotFoundException; RepositoryNotFoundException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_lifecycle_policy(x_amz_target, request_options=request_options)
        )

    async def get_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetGetLifecyclePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the lifecycle policy for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LifecyclePolicyNotFoundException; RepositoryNotFoundException;
                ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_lifecycle_policy(x_amz_target, request_options=request_options))

    async def put_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetPutLifecyclePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the lifecycle policy for the specified repository. For more information, see Lifecycle
        policy template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RepositoryNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_lifecycle_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLifecyclePolicyWithRawResponse:
        return self._with_raw_response


class LifecyclePolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLifecyclePolicyErrorBody]:
        """Deletes the lifecycle policy associated with the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLifecyclePolicy"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    def get_lifecycle_policy(
        self, x_amz_target: XAmzTargetGetLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetLifecyclePolicyErrorBody]:
        """Retrieves the lifecycle policy for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLifecyclePolicy"),
            headers=[
                param[XAmzTargetGetLifecyclePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    def put_lifecycle_policy(
        self, x_amz_target: XAmzTargetPutLifecyclePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutLifecyclePolicyErrorBody]:
        """Creates or updates the lifecycle policy for the specified repository. For more information, see Lifecycle
        policy template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutLifecyclePolicy"),
            headers=[
                param[XAmzTargetPutLifecyclePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_lifecycle_policy_error_mapper,
            request_options=request_options,
        )


class AsyncLifecyclePolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteLifecyclePolicyErrorBody]:
        """Deletes the lifecycle policy associated with the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteLifecyclePolicy"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryLifecyclePolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    async def get_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetGetLifecyclePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLifecyclePolicyErrorBody]:
        """Retrieves the lifecycle policy for the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetLifecyclePolicy"),
            headers=[
                param[XAmzTargetGetLifecyclePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_lifecycle_policy_error_mapper,
            request_options=request_options,
        )

    async def put_lifecycle_policy(
        self,
        x_amz_target: XAmzTargetPutLifecyclePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutLifecyclePolicyErrorBody]:
        """Creates or updates the lifecycle policy for the specified repository. For more information, see Lifecycle
        policy template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutLifecyclePolicy"),
            headers=[
                param[XAmzTargetPutLifecyclePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_lifecycle_policy_error_mapper,
            request_options=request_options,
        )
