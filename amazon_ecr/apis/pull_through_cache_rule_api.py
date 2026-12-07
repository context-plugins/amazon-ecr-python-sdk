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
from ..errors.create_pull_through_cache_rule_error import (
    CreatePullThroughCacheRuleErrorBody,
    create_pull_through_cache_rule_error_mapper,
)
from ..errors.delete_pull_through_cache_rule_error import (
    DeletePullThroughCacheRuleErrorBody,
    delete_pull_through_cache_rule_error_mapper,
)
from ..errors.describe_pull_through_cache_rules_error import (
    DescribePullThroughCacheRulesErrorBody,
    describe_pull_through_cache_rules_error_mapper,
)
from ..errors.update_pull_through_cache_rule_error import (
    UpdatePullThroughCacheRuleErrorBody,
    update_pull_through_cache_rule_error_mapper,
)
from ..errors.validate_pull_through_cache_rule_error import (
    ValidatePullThroughCacheRuleErrorBody,
    validate_pull_through_cache_rule_error_mapper,
)
from ..models.enums.x_amz_target_amazon_elastic_container_registry_pull_through_cache_rule_api import (
    XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApiOrStr,
)
from ..models.enums.x_amz_target_delete_pull_through_cache_rule import XAmzTargetDeletePullThroughCacheRuleOrStr
from ..models.enums.x_amz_target_describe_pull_through_cache_rules import XAmzTargetDescribePullThroughCacheRulesOrStr
from ..models.enums.x_amz_target_update_pull_through_cache_rule import XAmzTargetUpdatePullThroughCacheRuleOrStr
from ..models.enums.x_amz_target_validate_pull_through_cache_rule import XAmzTargetValidatePullThroughCacheRuleOrStr
from ..server.server import Server


class PullThroughCacheRuleApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PullThroughCacheRuleApiWithRawResponse(client, server, auth)

    def create_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a pull through cache rule. A pull through cache rule provides a way to cache images from an upstream
        registry source in your Amazon ECR private registry. For more information, see Using pull through cache rules in
        the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; PullThroughCacheRuleAlreadyExistsException;
                SecretNotFoundException; UnableToAccessSecretException; UnableToDecryptSecretValueException;
                UnsupportedUpstreamRegistryException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_pull_through_cache_rule(x_amz_target, request_options=request_options)
        )

    def delete_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetDeletePullThroughCacheRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a pull through cache rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; PullThroughCacheRuleNotFoundException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_pull_through_cache_rule(x_amz_target, request_options=request_options)
        )

    def describe_pull_through_cache_rules(
        self,
        x_amz_target: XAmzTargetDescribePullThroughCacheRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the pull through cache rules for a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; PullThroughCacheRuleNotFoundException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_pull_through_cache_rules(x_amz_target, request_options=request_options)
        )

    def update_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetUpdatePullThroughCacheRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing pull through cache rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; PullThroughCacheRuleNotFoundException; SecretNotFoundException;
                UnableToAccessSecretException; UnableToDecryptSecretValueException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_pull_through_cache_rule(x_amz_target, request_options=request_options)
        )

    def validate_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetValidatePullThroughCacheRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Validates an existing pull through cache rule for an upstream registry that requires authentication. This
        will retrieve the contents of the Amazon Web Services Secrets Manager secret, verify the syntax, and then
        validate that authentication to the upstream registry is successful.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; PullThroughCacheRuleNotFoundException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.validate_pull_through_cache_rule(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PullThroughCacheRuleApiWithRawResponse:
        return self._with_raw_response


class AsyncPullThroughCacheRuleApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPullThroughCacheRuleApiWithRawResponse(client, server, auth)

    async def create_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a pull through cache rule. A pull through cache rule provides a way to cache images from an upstream
        registry source in your Amazon ECR private registry. For more information, see Using pull through cache rules in
        the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; LimitExceededException; PullThroughCacheRuleAlreadyExistsException;
                SecretNotFoundException; UnableToAccessSecretException; UnableToDecryptSecretValueException;
                UnsupportedUpstreamRegistryException; ValidationException ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_pull_through_cache_rule(x_amz_target, request_options=request_options)
        )

    async def delete_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetDeletePullThroughCacheRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a pull through cache rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; PullThroughCacheRuleNotFoundException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_pull_through_cache_rule(x_amz_target, request_options=request_options)
        )

    async def describe_pull_through_cache_rules(
        self,
        x_amz_target: XAmzTargetDescribePullThroughCacheRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the pull through cache rules for a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; PullThroughCacheRuleNotFoundException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_pull_through_cache_rules(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetUpdatePullThroughCacheRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing pull through cache rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; PullThroughCacheRuleNotFoundException; SecretNotFoundException;
                UnableToAccessSecretException; UnableToDecryptSecretValueException; ValidationException ServerException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_pull_through_cache_rule(x_amz_target, request_options=request_options)
        )

    async def validate_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetValidatePullThroughCacheRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Validates an existing pull through cache rule for an upstream registry that requires authentication. This
        will retrieve the contents of the Amazon Web Services Secrets Manager secret, verify the syntax, and then
        validate that authentication to the upstream registry is successful.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterException; PullThroughCacheRuleNotFoundException; ValidationException
                ServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.validate_pull_through_cache_rule(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPullThroughCacheRuleApiWithRawResponse:
        return self._with_raw_response


class PullThroughCacheRuleApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePullThroughCacheRuleErrorBody]:
        """Creates a pull through cache rule. A pull through cache rule provides a way to cache images from an upstream
        registry source in your Amazon ECR private registry. For more information, see Using pull through cache rules in
        the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePullThroughCacheRule"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_pull_through_cache_rule_error_mapper,
            request_options=request_options,
        )

    def delete_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetDeletePullThroughCacheRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePullThroughCacheRuleErrorBody]:
        """Deletes a pull through cache rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePullThroughCacheRule"),
            headers=[
                param[XAmzTargetDeletePullThroughCacheRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_pull_through_cache_rule_error_mapper,
            request_options=request_options,
        )

    def describe_pull_through_cache_rules(
        self,
        x_amz_target: XAmzTargetDescribePullThroughCacheRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePullThroughCacheRulesErrorBody]:
        """Returns the pull through cache rules for a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePullThroughCacheRules"),
            headers=[
                param[XAmzTargetDescribePullThroughCacheRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_pull_through_cache_rules_error_mapper,
            request_options=request_options,
        )

    def update_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetUpdatePullThroughCacheRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePullThroughCacheRuleErrorBody]:
        """Updates an existing pull through cache rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePullThroughCacheRule"),
            headers=[
                param[XAmzTargetUpdatePullThroughCacheRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_pull_through_cache_rule_error_mapper,
            request_options=request_options,
        )

    def validate_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetValidatePullThroughCacheRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ValidatePullThroughCacheRuleErrorBody]:
        """Validates an existing pull through cache rule for an upstream registry that requires authentication. This
        will retrieve the contents of the Amazon Web Services Secrets Manager secret, verify the syntax, and then
        validate that authentication to the upstream registry is successful.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ValidatePullThroughCacheRule"),
            headers=[
                param[XAmzTargetValidatePullThroughCacheRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=validate_pull_through_cache_rule_error_mapper,
            request_options=request_options,
        )


class AsyncPullThroughCacheRuleApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePullThroughCacheRuleErrorBody]:
        """Creates a pull through cache rule. A pull through cache rule provides a way to cache images from an upstream
        registry source in your Amazon ECR private registry. For more information, see Using pull through cache rules in
        the Amazon Elastic Container Registry User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePullThroughCacheRule"),
            headers=[
                param[XAmzTargetAmazonElasticContainerRegistryPullThroughCacheRuleApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_pull_through_cache_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetDeletePullThroughCacheRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePullThroughCacheRuleErrorBody]:
        """Deletes a pull through cache rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePullThroughCacheRule"),
            headers=[
                param[XAmzTargetDeletePullThroughCacheRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_pull_through_cache_rule_error_mapper,
            request_options=request_options,
        )

    async def describe_pull_through_cache_rules(
        self,
        x_amz_target: XAmzTargetDescribePullThroughCacheRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePullThroughCacheRulesErrorBody]:
        """Returns the pull through cache rules for a registry.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePullThroughCacheRules"),
            headers=[
                param[XAmzTargetDescribePullThroughCacheRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_pull_through_cache_rules_error_mapper,
            request_options=request_options,
        )

    async def update_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetUpdatePullThroughCacheRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePullThroughCacheRuleErrorBody]:
        """Updates an existing pull through cache rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePullThroughCacheRule"),
            headers=[
                param[XAmzTargetUpdatePullThroughCacheRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_pull_through_cache_rule_error_mapper,
            request_options=request_options,
        )

    async def validate_pull_through_cache_rule(
        self,
        x_amz_target: XAmzTargetValidatePullThroughCacheRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ValidatePullThroughCacheRuleErrorBody]:
        """Validates an existing pull through cache rule for an upstream registry that requires authentication. This
        will retrieve the contents of the Amazon Web Services Secrets Manager secret, verify the syntax, and then
        validate that authentication to the upstream registry is successful.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ValidatePullThroughCacheRule"),
            headers=[
                param[XAmzTargetValidatePullThroughCacheRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=validate_pull_through_cache_rule_error_mapper,
            request_options=request_options,
        )
