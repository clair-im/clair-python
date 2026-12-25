from __future__ import annotations

import asyncio
import json
import os
import random
import time
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator, Mapping
from dataclasses import dataclass
from importlib.metadata import version
from typing import Any, TypedDict

import httpx

from ._errors import ClairAPIError, ClairConnectionError, ClairError
from ._generated import AsyncEndpoints, Endpoints

RETRY_CODES = {
    "rate_limit_exceeded",
    "concurrency_limit_exceeded",
    "internal",
    "scrape_failed",
    "timeout",
    "overloaded",
    "authentication_unavailable",
    "credits_unavailable",
    "dependency_unavailable",
}


@dataclass(frozen=True)
class ResponseMeta:
    """What a successful call cost. `items_billed` is 1, or an area search's map tiles."""

    path: str
    request_id: str | None
    items_billed: int | None
    cost_usd: float | None
    balance_remaining_usd: float | None


class AccountBalance(TypedDict):
    available_usd: float


class AccountUsage(TypedDict):
    since: str
    spent_usd: float
    billed_requests: int


class AccountRateLimit(TypedDict):
    limit: int
    remaining: int
    window_seconds: int
    resets_at: str


class Account(TypedDict):
    account_id: str
    balance: AccountBalance
    usage: AccountUsage
    concurrency_limit: int
    rate_limit: AccountRateLimit


class _Settings:
    """What both clients share: the options, and how a request and an answer are read."""

    def __init__(
        self,
        api_key: str | None,
        base_url: str,
        timeout: float,
        max_retries: int,
        on_response: Callable[[ResponseMeta], None] | None,
    ) -> None:
        key = api_key or os.environ.get("CLAIR_API_KEY")
        if not key:
            raise ClairError(
                "No API key. Pass api_key or set CLAIR_API_KEY. "
                "Create one at https://clair.im/dashboard"
            )
        self.http: dict[str, Any] = {
            "base_url": base_url,
            "timeout": timeout,
            "headers": {
                "Authorization": f"Bearer {key}",
                "User-Agent": f"clair-python/{version('clair-sdk')}",
            },
        }
        self.max_retries = max_retries
        self.on_response = on_response

    def read(self, path: str, response: httpx.Response, attempt: int) -> tuple[Any, float | None]:
        """The answer, or how many seconds to wait before trying again. Raises on other errors."""
        try:
            body = response.json()
        except ValueError as error:
            if response.is_success:
                raise ClairConnectionError(f"{path}: the answer was not JSON") from error
            body = {}
        if response.is_success:
            if self.on_response:
                self.on_response(_meta(path, response.headers))
            return body, None
        # An answer without a code came from the network in front of the API.
        code = body.get("error") or ("overloaded" if response.status_code >= 500 else "unknown")
        if attempt < self.max_retries and code in RETRY_CODES:
            wait = _number(response.headers.get("retry-after")) or 2.0**attempt
            return None, wait * (1 + random.random() / 2)
        detail = body.get("detail")
        raise ClairAPIError(
            response.status_code,
            code,
            "; ".join(detail) if isinstance(detail, list) else detail or response.reason_phrase,
            response.headers.get("x-request-id") or body.get("request_id"),
        )


def _number(value: str | None) -> float | None:
    try:
        return None if value is None else float(value)
    except ValueError:
        return None


def _meta(path: str, headers: httpx.Headers) -> ResponseMeta:
    items = _number(headers.get("x-items-billed"))
    return ResponseMeta(
        path=path,
        request_id=headers.get("x-request-id"),
        items_billed=None if items is None else int(items),
        cost_usd=_number(headers.get("x-request-cost-usd")),
        balance_remaining_usd=_number(headers.get("x-balance-remaining-usd")),
    )


def _query(params: Mapping[str, Any] | None) -> dict[str, str]:
    def text(value: Any) -> str:
        return value if isinstance(value, str) else json.dumps(value)

    return {name: text(value) for name, value in (params or {}).items() if value is not None}


def _next_params(params: dict[str, Any], cursor: str) -> dict[str, Any]:
    # A page number only opens the first page. On Facebook, `page` is a name and stays.
    kept = {k: v for k, v in params.items() if not (k == "page" and isinstance(v, int))}
    return {**kept, "cursor": cursor}


def _lost(path: str, error: httpx.HTTPError) -> ClairConnectionError:
    timed_out = isinstance(error, httpx.TimeoutException)
    return ClairConnectionError(f"{path}: {'no answer in time' if timed_out else error}")


class Clair(Endpoints):
    """The Clair API. Close it when you are done, or use it in a `with` block.

    Args:
        api_key: Your API key. Default: the `CLAIR_API_KEY` environment variable.
        timeout: Seconds one try may take. The default is past the slowest endpoint's own limit.
        max_retries: How often to try again when Clair is busy or a page failed to load.
        on_response: Called after each successful call with what it cost.
    """

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str = "https://api.clair.im",
        timeout: float = 160,
        max_retries: int = 2,
        on_response: Callable[[ResponseMeta], None] | None = None,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        super().__init__()
        self._settings = _Settings(api_key, base_url, timeout, max_retries, on_response)
        self._http = httpx.Client(transport=transport, **self._settings.http)

    def get(self, path: str, params: Mapping[str, Any] | None = None) -> Any:
        """Calls any endpoint by its path. The named methods use this."""
        attempt = 0
        while True:
            try:
                response = self._http.get(path, params=_query(params))
            except httpx.HTTPError as error:
                raise _lost(path, error) from error
            body, wait = self._settings.read(path, response, attempt)
            if wait is None:
                return body
            time.sleep(wait)
            attempt += 1

    def account(self) -> Account:
        """Your balance, the last 30 days' spend, and your limits. Never billed."""
        return self.get("/v1/account")

    def paginate(
        self, method: Callable[..., Any], *, max_pages: int, **params: Any
    ) -> Iterator[dict[str, Any]]:
        """Yields a list's results across its pages. Each page is one billed call.

        for review in clair.paginate(clair.trustpilot.reviews, max_pages=3, domain="stripe.com"):
        """
        for _ in range(max_pages):
            page = method(**params)
            yield from page["results"]
            if not page["next_cursor"]:
                return
            params = _next_params(params, page["next_cursor"])

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> Clair:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()


class AsyncClair(AsyncEndpoints):
    """The Clair API for asyncio. Takes the same arguments as `Clair`."""

    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str = "https://api.clair.im",
        timeout: float = 160,
        max_retries: int = 2,
        on_response: Callable[[ResponseMeta], None] | None = None,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        super().__init__()
        self._settings = _Settings(api_key, base_url, timeout, max_retries, on_response)
        self._http = httpx.AsyncClient(transport=transport, **self._settings.http)

    async def get(self, path: str, params: Mapping[str, Any] | None = None) -> Any:
        """Calls any endpoint by its path. The named methods use this."""
        attempt = 0
        while True:
            try:
                response = await self._http.get(path, params=_query(params))
            except httpx.HTTPError as error:
                raise _lost(path, error) from error
            body, wait = self._settings.read(path, response, attempt)
            if wait is None:
                return body
            await asyncio.sleep(wait)
            attempt += 1

    async def account(self) -> Account:
        """Your balance, the last 30 days' spend, and your limits. Never billed."""
        return await self.get("/v1/account")

    async def paginate(
        self, method: Callable[..., Awaitable[Any]], *, max_pages: int, **params: Any
    ) -> AsyncIterator[dict[str, Any]]:
        """Yields a list's results across its pages. Each page is one billed call."""
        for _ in range(max_pages):
            page = await method(**params)
            for result in page["results"]:
                yield result
            if not page["next_cursor"]:
                return
            params = _next_params(params, page["next_cursor"])

    async def close(self) -> None:
        await self._http.aclose()

    async def __aenter__(self) -> AsyncClair:
        return self

    async def __aexit__(self, *_: object) -> None:
        await self.close()
