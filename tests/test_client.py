from __future__ import annotations

import asyncio
from typing import Any

import httpx
import pytest

from clair_sdk import AsyncClair, Clair, ClairAPIError, ClairConnectionError, ClairError
from clair_sdk.types import AmazonProductResponse


def answers(*items: httpx.Response) -> tuple[httpx.MockTransport, list[httpx.Request]]:
    """A transport that gives `items` in order, and the requests it got."""
    queue, seen = list(items), []

    def handle(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return queue.pop(0)

    return httpx.MockTransport(handle), seen


def ok(body: Any = None, **headers: str) -> httpx.Response:
    return httpx.Response(200, json=body or {}, headers=headers)


def fail(status: int, code: str) -> httpx.Response:
    headers = {"retry-after": "0.001", "x-request-id": "r"}
    return httpx.Response(status, json={"error": code, "detail": "why"}, headers=headers)


def pages() -> list[httpx.Response]:
    return [
        ok({"results": [1, 2], "next_cursor": "c1"}),
        ok({"results": [3], "next_cursor": "c2"}),
        ok({"results": [4], "next_cursor": None}),
    ]


def queries(seen: list[httpx.Request]) -> list[dict[str, str]]:
    return [dict(r.url.params) for r in seen]


def test_sends_the_key_the_path_and_the_parameters() -> None:
    transport, seen = answers(ok({"product": {}}), ok(), ok(), ok())
    with Clair("key", transport=transport) as clair:
        answer: AmazonProductResponse = clair.amazon.product(asin="a b&c")
        assert not answer["product"]
        clair.linkedin.company_posts(company="stripe")
        clair.scrape(url="https://a.com", render=True, actions=[{"type": "wait", "ms": 5}])
        clair.google_search(q="x", from_="2026-01-01", page=2)
    assert str(seen[0].url) == "https://api.clair.im/v1/amazon/product?asin=a+b%26c"
    assert seen[0].headers["authorization"] == "Bearer key"
    assert seen[1].url.path == "/v1/linkedin/company-posts"
    assert queries(seen)[2:] == [
        {"url": "https://a.com", "render": "true", "actions": '[{"type": "wait", "ms": 5}]'},
        {"q": "x", "from": "2026-01-01", "page": "2"},
    ]


def test_needs_a_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CLAIR_API_KEY", raising=False)
    with pytest.raises(ClairError, match="No API key"):
        Clair()


def test_reports_what_a_call_cost() -> None:
    costs: list[Any] = []
    billed = {"x-items-billed": "4", "x-request-cost-usd": "0.024", "x-request-id": "r"}
    transport, _ = answers(ok({}, **billed), ok())
    clair = Clair("key", transport=transport, on_response=costs.append)
    clair.google_maps.area(q="cafe", latitude=1, longitude=2)
    clair.account()
    assert (costs[0].items_billed, costs[0].cost_usd, costs[0].request_id) == (4, 0.024, "r")
    assert costs[1].cost_usd is None


def test_tries_again_when_busy_and_stops_after_max_retries() -> None:
    busy = [fail(429, "concurrency_limit_exceeded"), fail(502, "scrape_failed")]
    transport, seen = answers(*busy, ok({"ok": 1}))
    assert Clair("key", transport=transport).get("/v1/domain") == {"ok": 1}
    assert len(seen) == 3
    transport, seen = answers(fail(503, "overloaded"), fail(503, "overloaded"))
    with pytest.raises(ClairAPIError):
        Clair("key", transport=transport, max_retries=1).domain(domain="x.com")
    assert len(seen) == 2


@pytest.mark.parametrize(
    ("status", "code"),
    [(429, "quota_exceeded"), (404, "not_found"), (400, "bad_request"), (502, "target_blocked")],
)
def test_does_not_repeat_a_call_that_would_fail_again(status: int, code: str) -> None:
    transport, seen = answers(fail(status, code))
    with pytest.raises(ClairAPIError) as raised:
        Clair("key", transport=transport).domain(domain="x.com")
    error = raised.value
    assert (error.status, error.code, error.detail, error.request_id) == (status, code, "why", "r")
    assert len(seen) == 1


def test_joins_a_list_of_details() -> None:
    body = {"error": "bad_request", "detail": ["q: is required", "page: must be a number"]}
    transport, _ = answers(httpx.Response(400, json=body))
    with pytest.raises(ClairAPIError) as raised:
        Clair("key", transport=transport).domain(domain="x.com")
    assert raised.value.detail == "q: is required; page: must be a number"


def test_survives_an_error_page_that_is_not_json() -> None:
    transport, _ = answers(httpx.Response(502, text="<html>"))
    with pytest.raises(ClairAPIError, match="502 overloaded"):
        Clair("key", transport=transport, max_retries=0).domain(domain="x.com")


@pytest.mark.parametrize("error", [httpx.ConnectError("refused"), httpx.ReadTimeout("slow")])
def test_reports_a_lost_connection_once(error: Exception) -> None:
    calls = []

    def lose(request: httpx.Request) -> httpx.Response:
        calls.append(request)
        raise error

    with pytest.raises(ClairConnectionError):
        Clair("key", transport=httpx.MockTransport(lose)).domain(domain="x.com")
    assert len(calls) == 1


def test_pages_until_the_end_or_max_pages() -> None:
    transport, seen = answers(*pages())
    clair = Clair("key", transport=transport)
    every: list[Any] = list(clair.paginate(clair.google_search, max_pages=9, q="x", page=2))
    assert every == [1, 2, 3, 4]
    assert queries(seen) == [
        {"q": "x", "page": "2"},
        {"q": "x", "cursor": "c1"},
        {"q": "x", "cursor": "c2"},
    ]
    transport, seen = answers(*pages())
    clair = Clair("key", transport=transport)
    some: list[Any] = list(clair.paginate(clair.facebook.posts, max_pages=2, page="NASA"))
    assert some == [1, 2, 3]
    assert queries(seen)[1] == {"page": "NASA", "cursor": "c1"}


def test_async_client() -> None:
    async def run(transport: httpx.MockTransport) -> list[Any]:
        async with AsyncClair("key", transport=transport) as clair:
            assert not (await clair.amazon.product(asin="x"))["product"]
            found = clair.paginate(clair.reddit.search, max_pages=5, q="x")
            return [result async for result in found]

    transport, seen = answers(ok({"product": {}}), fail(503, "overloaded"), *pages())
    assert asyncio.run(run(transport)) == [1, 2, 3, 4]
    assert len(seen) == 5


def test_both_clients_have_every_method() -> None:
    def names(client: Clair | AsyncClair) -> set[str]:
        found = {n for n in dir(client) if not n.startswith("_")}
        groups = {n for n in found if hasattr(getattr(client, n), "get")}
        inner = {f"{g}.{m}" for g in groups for m in dir(getattr(client, g)) if m[0] != "_"}
        return found | inner

    sync, aio = names(Clair("key")), names(AsyncClair("key"))
    assert sync == aio
    assert "google_maps.search" in sync
