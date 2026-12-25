# Clair for Python

The Python SDK for [Clair](https://clair.im): live web data for AI agents and
workflows. Get structured data from Google, Amazon, LinkedIn, Instagram and more
through one API, with typed answers for every endpoint.

```bash
pip install clair-sdk
```

Needs Python 3.10 or newer.

## Start

Create a key on the [dashboard](https://clair.im/dashboard) and set it as
`CLAIR_API_KEY`. New accounts get $1 of free credit once, with no card.

```python
from clair_sdk import Clair

clair = Clair()

places = clair.google_maps.search(q="dentists in Denver", places=40)
for place in places["results"]:
    print(place["title"], place["phone"], place["website"])

product = clair.amazon.product(asin="B0CF3VGQFL", country="us")["product"]
print(product["title"], product["price"], product["currency"])
```

Methods are named after the endpoint's path: `/v1/google-search` is
`clair.google_search`, and `/v1/linkedin/company-posts` is
`clair.linkedin.company_posts`. Your editor shows each one's parameters and
fields. The [docs](https://clair.im/docs) describe them too. A parameter that is
a Python keyword takes an underscore: `from_`.

A value the source does not show is `None`.

## Page through a list

Each page is one billed call, so you say how many you want at most.

```python
for review in clair.paginate(clair.trustpilot.reviews, max_pages=3, domain="stripe.com"):
    print(review["rating"], review["title"])
```

## Use it with asyncio

```python
import asyncio
from clair_sdk import AsyncClair


async def main():
    async with AsyncClair() as clair:
        profile, company = await asyncio.gather(
            clair.instagram.profile(username="nasa"),
            clair.linkedin.company(company="stripe"),
        )


asyncio.run(main())
```

An account runs 5 calls at once, or 10 after its first top-up.

## Handle errors

```python
from clair_sdk import ClairAPIError

try:
    clair.amazon.product(asin="B0ZZZZZZZZ")
except ClairAPIError as error:
    if error.code == "not_found":
        ...
    elif error.code == "quota_exceeded":
        ...  # out of credit: top up at https://clair.im/dashboard/billing
    else:
        raise
```

The client tries again by itself, twice, when Clair is busy or a page failed to
load. Change that with `Clair(max_retries=0)`. If no answer arrives, it raises
`ClairConnectionError` and does not repeat the call, because the first one may
have been billed. All [error codes](https://clair.im/docs/authentication#errors)
are in the docs.

## Watch what you spend

```python
clair = Clair(on_response=lambda meta: print(meta.path, meta.cost_usd, meta.balance_remaining_usd))

clair.account()["balance"]["available_usd"]  # free
```

See [pricing](https://clair.im/pricing) for what each endpoint costs.

## Types

Every answer is a `TypedDict` in `clair_sdk.types`:

```python
from clair_sdk.types import AmazonProductResponse
```

To call an endpoint newer than your version, use its path:
`clair.get("/v1/google-search", {"q": "coffee"})`.

## Contribute

`src/clair_sdk/_generated.py` is written from Clair's public
[OpenAPI specs](https://clair.im/docs/response-format) by
`uv run scripts/generate.py`. Everything else is written by hand.

```bash
uv sync
uv run ruff check && uv run mypy && uv run pytest
```

Questions: [hello@clair.im](mailto:hello@clair.im) or an
[issue](https://github.com/clair-im/clair-python/issues).

## License

[MIT](LICENSE)
