from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_hip4_question_error import GetHip4QuestionErrorBody, get_hip4_question_error_mapper
from ..errors.list_hip4_questions_error import ListHip4QuestionsErrorBody, list_hip4_questions_error_mapper
from ..models.api_response_hip4_question import ApiResponseHip4Question
from ..models.api_response_hip4_question_array import ApiResponseHip4QuestionArray
from ..server.server import Server


class Hip4OutcomesQuestions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip4OutcomesQuestionsWithRawResponse(client, server, auth)

    def get_hip4_question(
        self, question_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseHip4Question:
        """Get one HIP-4 question grouping by question ID.

        Args:
            question_id: Numeric HIP-4 question ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-4 question

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hip4_question(question_id, request_options=request_options))

    def list_hip4_questions(
        self, *, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseHip4QuestionArray:
        """List HIP-4 question groupings. A question groups one or more binary outcome markets. Use cursor pagination
        for full crawls.

        Args:
            cursor: Question ID cursor for pagination.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-4 questions

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.list_hip4_questions(cursor=cursor, limit=limit, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> Hip4OutcomesQuestionsWithRawResponse:
        return self._with_raw_response


class AsyncHip4OutcomesQuestions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip4OutcomesQuestionsWithRawResponse(client, server, auth)

    async def get_hip4_question(
        self, question_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseHip4Question:
        """Get one HIP-4 question grouping by question ID.

        Args:
            question_id: Numeric HIP-4 question ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-4 question

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hip4_question(question_id, request_options=request_options))

    async def list_hip4_questions(
        self,
        *,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseHip4QuestionArray:
        """List HIP-4 question groupings. A question groups one or more binary outcome markets. Use cursor pagination
        for full crawls.

        Args:
            cursor: Question ID cursor for pagination.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-4 questions

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.list_hip4_questions(
                cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHip4OutcomesQuestionsWithRawResponse:
        return self._with_raw_response


class Hip4OutcomesQuestionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip4_question(
        self, question_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4Question, GetHip4QuestionErrorBody]:
        """Get one HIP-4 question grouping by question ID.

        Args:
            question_id: Numeric HIP-4 question ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/questions/{question_id}"),
            path_params=[param[int]("question_id", question_id)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip4Question],
            error_mapper=get_hip4_question_error_mapper,
            request_options=request_options,
        )

    def list_hip4_questions(
        self, *, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4QuestionArray, ListHip4QuestionsErrorBody]:
        """List HIP-4 question groupings. A question groups one or more binary outcome markets. Use cursor pagination
        for full crawls.

        Args:
            cursor: Question ID cursor for pagination.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/questions"),
            query_params=[param[int | None]("cursor", cursor), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip4QuestionArray],
            error_mapper=list_hip4_questions_error_mapper,
            request_options=request_options,
        )


class AsyncHip4OutcomesQuestionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip4_question(
        self, question_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4Question, GetHip4QuestionErrorBody]:
        """Get one HIP-4 question grouping by question ID.

        Args:
            question_id: Numeric HIP-4 question ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/questions/{question_id}"),
            path_params=[param[int]("question_id", question_id)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip4Question],
            error_mapper=get_hip4_question_error_mapper,
            request_options=request_options,
        )

    async def list_hip4_questions(
        self,
        *,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseHip4QuestionArray, ListHip4QuestionsErrorBody]:
        """List HIP-4 question groupings. A question groups one or more binary outcome markets. Use cursor pagination
        for full crawls.

        Args:
            cursor: Question ID cursor for pagination.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/questions"),
            query_params=[param[int | None]("cursor", cursor), param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip4QuestionArray],
            error_mapper=list_hip4_questions_error_mapper,
            request_options=request_options,
        )
