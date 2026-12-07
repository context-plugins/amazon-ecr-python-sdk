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
from ..errors.delete_registry_policy_error import DeleteRegistryPolicyErrorBody, delete_registry_policy_error_mapper
from ..errors.get_registry_policy_error import GetRegistryPolicyErrorBody, get_registry_policy_error_mapper
from ..errors.put_registry_policy_error import PutRegistryPolicyErrorBody, put_registry_policy_error_mapper
from ..models.enums.x_amz_target_amazon_elastic_container_registry_registry_policy_api import (
    XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApiOrStr,
)
from ..models.enums.x_amz_target_get_registry_policy import XAmzTargetGetRegistryPolicyOrStr
from ..models.enums.x_amz_target_put_registry_policy import XAmzTargetPutRegistryPolicyOrStr
from ..server.server import Server


class RegistryPolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RegistryPolicyWithRawResponse(client, server, auth)

    def delete_registry_policy(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the registry permissions policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RegistryPolicyNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_registry_policy(x_amz_target, request_options=request_options))

    def get_registry_policy(
        self, x_amz_target: XAmzTargetGetRegistryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the permissions policy for a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RegistryPolicyNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_registry_policy(x_amz_target, request_options=request_options))

    def put_registry_policy(
        self, x_amz_target: XAmzTargetPutRegistryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates the permissions policy for your registry. A registry policy is used to specify permissions
        for another Amazon Web Services account and is used when configuring cross-account replication. For more
        information, see Registry permissions in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_registry_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> RegistryPolicyWithRawResponse:
        return self._with_raw_response


class AsyncRegistryPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRegistryPolicyWithRawResponse(client, server, auth)

    async def delete_registry_policy(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the registry permissions policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RegistryPolicyNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_registry_policy(x_amz_target, request_options=request_options)
        )

    async def get_registry_policy(
        self,
        x_amz_target: XAmzTargetGetRegistryPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the permissions policy for a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; RegistryPolicyNotFoundException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_registry_policy(x_amz_target, request_options=request_options))

    async def put_registry_policy(
        self,
        x_amz_target: XAmzTargetPutRegistryPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the permissions policy for your registry. A registry policy is used to specify permissions
        for another Amazon Web Services account and is used when configuring cross-account replication. For more
        information, see Registry permissions in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_registry_policy(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRegistryPolicyWithRawResponse:
        return self._with_raw_response


class RegistryPolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_registry_policy(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRegistryPolicyErrorBody]:
        """Deletes the registry permissions policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRegistryPolicy"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_registry_policy_error_mapper,
            request_options=request_options,
        )

    def get_registry_policy(
        self, x_amz_target: XAmzTargetGetRegistryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRegistryPolicyErrorBody]:
        """Retrieves the permissions policy for a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRegistryPolicy"),
            headers=[
                param[XAmzTargetGetRegistryPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_registry_policy_error_mapper,
            request_options=request_options,
        )

    def put_registry_policy(
        self, x_amz_target: XAmzTargetPutRegistryPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutRegistryPolicyErrorBody]:
        """Creates or updates the permissions policy for your registry. A registry policy is used to specify permissions
        for another Amazon Web Services account and is used when configuring cross-account replication. For more
        information, see Registry permissions in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRegistryPolicy"),
            headers=[
                param[XAmzTargetPutRegistryPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_registry_policy_error_mapper,
            request_options=request_options,
        )


class AsyncRegistryPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_registry_policy(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRegistryPolicyErrorBody]:
        """Deletes the registry permissions policy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRegistryPolicy"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryRegistryPolicyApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_registry_policy_error_mapper,
            request_options=request_options,
        )

    async def get_registry_policy(
        self,
        x_amz_target: XAmzTargetGetRegistryPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRegistryPolicyErrorBody]:
        """Retrieves the permissions policy for a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRegistryPolicy"),
            headers=[
                param[XAmzTargetGetRegistryPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_registry_policy_error_mapper,
            request_options=request_options,
        )

    async def put_registry_policy(
        self,
        x_amz_target: XAmzTargetPutRegistryPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRegistryPolicyErrorBody]:
        """Creates or updates the permissions policy for your registry. A registry policy is used to specify permissions
        for another Amazon Web Services account and is used when configuring cross-account replication. For more
        information, see Registry permissions in the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRegistryPolicy"),
            headers=[
                param[XAmzTargetPutRegistryPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_registry_policy_error_mapper,
            request_options=request_options,
        )
