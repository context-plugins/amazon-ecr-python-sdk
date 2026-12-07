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
from ..errors.delete_signing_configuration_error import (
    DeleteSigningConfigurationErrorBody,
    delete_signing_configuration_error_mapper,
)
from ..errors.get_signing_configuration_error import (
    GetSigningConfigurationErrorBody,
    get_signing_configuration_error_mapper,
)
from ..errors.put_signing_configuration_error import (
    PutSigningConfigurationErrorBody,
    put_signing_configuration_error_mapper,
)
from ..models.enums.x_amz_target_amazon_elastic_container_registry_signing_configuration_api import (
    XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApiOrStr,
)
from ..models.enums.x_amz_target_get_signing_configuration import XAmzTargetGetSigningConfigurationOrStr
from ..models.enums.x_amz_target_put_signing_configuration import XAmzTargetPutSigningConfigurationOrStr
from ..server.server import Server


class SigningConfigurationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SigningConfigurationApiWithRawResponse(client, server, auth)

    def delete_signing_configuration(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the registry's signing configuration. Images pushed after deletion of the signing configuration will
        no longer be automatically signed. For more information, see Managed signing in the Amazon Elastic Container
        Registry User Guide. Deleting the signing configuration does not affect existing image signatures.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServerException SigningConfigurationNotFoundException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_signing_configuration(x_amz_target, request_options=request_options)
        )

    def get_signing_configuration(
        self,
        x_amz_target: XAmzTargetGetSigningConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the registry's signing configuration, which defines rules for automatically signing images using
        Amazon Web Services Signer. For more information, see Managed signing in the Amazon Elastic Container Registry
        User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; SigningConfigurationNotFoundException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_signing_configuration(x_amz_target, request_options=request_options))

    def put_signing_configuration(
        self,
        x_amz_target: XAmzTargetPutSigningConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the registry's signing configuration, which defines rules for automatically signing images
        with Amazon Web Services Signer. For more information, see Managed signing in the Amazon Elastic Container
        Registry User Guide. To successfully generate a signature, the IAM principal pushing images must have permission
        to sign payloads with the Amazon Web Services Signer signing profile referenced in the signing configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_signing_configuration(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> SigningConfigurationApiWithRawResponse:
        return self._with_raw_response


class AsyncSigningConfigurationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSigningConfigurationApiWithRawResponse(client, server, auth)

    async def delete_signing_configuration(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the registry's signing configuration. Images pushed after deletion of the signing configuration will
        no longer be automatically signed. For more information, see Managed signing in the Amazon Elastic Container
        Registry User Guide. Deleting the signing configuration does not affect existing image signatures.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServerException SigningConfigurationNotFoundException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_signing_configuration(x_amz_target, request_options=request_options)
        )

    async def get_signing_configuration(
        self,
        x_amz_target: XAmzTargetGetSigningConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the registry's signing configuration, which defines rules for automatically signing images using
        Amazon Web Services Signer. For more information, see Managed signing in the Amazon Elastic Container Registry
        User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; SigningConfigurationNotFoundException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_signing_configuration(x_amz_target, request_options=request_options)
        )

    async def put_signing_configuration(
        self,
        x_amz_target: XAmzTargetPutSigningConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the registry's signing configuration, which defines rules for automatically signing images
        with Amazon Web Services Signer. For more information, see Managed signing in the Amazon Elastic Container
        Registry User Guide. To successfully generate a signature, the IAM principal pushing images must have permission
        to sign payloads with the Amazon Web Services Signer signing profile referenced in the signing configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_signing_configuration(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSigningConfigurationApiWithRawResponse:
        return self._with_raw_response


class SigningConfigurationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_signing_configuration(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSigningConfigurationErrorBody]:
        """Deletes the registry's signing configuration. Images pushed after deletion of the signing configuration will
        no longer be automatically signed. For more information, see Managed signing in the Amazon Elastic Container
        Registry User Guide. Deleting the signing configuration does not affect existing image signatures.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSigningConfiguration"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_signing_configuration_error_mapper,
            request_options=request_options,
        )

    def get_signing_configuration(
        self,
        x_amz_target: XAmzTargetGetSigningConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSigningConfigurationErrorBody]:
        """Retrieves the registry's signing configuration, which defines rules for automatically signing images using
        Amazon Web Services Signer. For more information, see Managed signing in the Amazon Elastic Container Registry
        User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSigningConfiguration"),
            headers=[
                param[XAmzTargetGetSigningConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_signing_configuration_error_mapper,
            request_options=request_options,
        )

    def put_signing_configuration(
        self,
        x_amz_target: XAmzTargetPutSigningConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutSigningConfigurationErrorBody]:
        """Creates or updates the registry's signing configuration, which defines rules for automatically signing images
        with Amazon Web Services Signer. For more information, see Managed signing in the Amazon Elastic Container
        Registry User Guide. To successfully generate a signature, the IAM principal pushing images must have permission
        to sign payloads with the Amazon Web Services Signer signing profile referenced in the signing configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutSigningConfiguration"),
            headers=[
                param[XAmzTargetPutSigningConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_signing_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncSigningConfigurationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_signing_configuration(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSigningConfigurationErrorBody]:
        """Deletes the registry's signing configuration. Images pushed after deletion of the signing configuration will
        no longer be automatically signed. For more information, see Managed signing in the Amazon Elastic Container
        Registry User Guide. Deleting the signing configuration does not affect existing image signatures.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteSigningConfiguration"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistrySigningConfigurationApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_signing_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_signing_configuration(
        self,
        x_amz_target: XAmzTargetGetSigningConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSigningConfigurationErrorBody]:
        """Retrieves the registry's signing configuration, which defines rules for automatically signing images using
        Amazon Web Services Signer. For more information, see Managed signing in the Amazon Elastic Container Registry
        User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetSigningConfiguration"),
            headers=[
                param[XAmzTargetGetSigningConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_signing_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_signing_configuration(
        self,
        x_amz_target: XAmzTargetPutSigningConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutSigningConfigurationErrorBody]:
        """Creates or updates the registry's signing configuration, which defines rules for automatically signing images
        with Amazon Web Services Signer. For more information, see Managed signing in the Amazon Elastic Container
        Registry User Guide. To successfully generate a signature, the IAM principal pushing images must have permission
        to sign payloads with the Amazon Web Services Signer signing profile referenced in the signing configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutSigningConfiguration"),
            headers=[
                param[XAmzTargetPutSigningConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_signing_configuration_error_mapper,
            request_options=request_options,
        )
