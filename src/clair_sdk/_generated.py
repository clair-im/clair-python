# Generated from https://clair.im/openapi by scripts/generate.py. Do not edit.
from __future__ import annotations

from collections.abc import Awaitable, Callable, Mapping, Sequence
from typing import Any, Literal, TypedDict

from typing_extensions import NotRequired


class AmazonSearchResponseQuery(TypedDict):
    q: str | None
    page: int
    category_id: str | None
    seller_id: str | None
    """Only this seller's listings, as on the seller's storefront."""
    sort_by: str
    min_price: float | None
    max_price: float | None
    brand: str | None
    prime: bool
    condition: str | None
    min_rating: Literal[4] | None
    deals: str | None
    country: str
    zip_code: str | None
    """The delivery location prices and delivery are for."""


class AmazonSearchResponseResultsCoupon(TypedDict):
    text: str
    price_text: str | None
    """The price as the page prints it."""
    price: float | None


class AmazonSearchResponseResultsOtherOffers(TypedDict):
    min_price_text: str
    min_price: float | None
    offers_count: int | None


class AmazonSearchResponseResults(TypedDict):
    position: int
    asin: str
    title: str
    url: str
    """Absolute URL."""
    price_text: str | None
    """The price as the page prints it."""
    price: float | None
    currency: str | None
    """ISO 4217 code, such as USD."""
    original_price_text: str | None
    original_price: float | None
    rating: float | None
    ratings_count: int | None
    badge: str | None
    sales_volume: str | None
    """As Amazon prints it, "1K+ bought in past month"."""
    image_url: str | None
    sponsored: bool
    """Paid placement. Only search keeps these; lookup and seller products drop them."""
    is_prime: bool | None
    """Amazon US only: true when the card offers Prime delivery, false when it shows delivery without Prime. Other marketplaces show no Prime marker, so this is null there, as it is for a card with no delivery."""
    delivery: str | None
    coupon: AmazonSearchResponseResultsCoupon | None
    other_offers: AmazonSearchResponseResultsOtherOffers | None
    """The card's "More Buying Choices" line: cheapest other offer and how many there are."""


class AmazonSearchResponse(TypedDict):
    engine: Literal['amazon']
    """Always "amazon"."""
    family: Literal['ecommerce']
    """Always "ecommerce"."""
    query: AmazonSearchResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[AmazonSearchResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class AmazonProductResponseQuery(TypedDict):
    asin: str
    country: str
    zip_code: str | None
    """The delivery location prices and delivery are for."""


class AmazonProductResponseProductSoldBy(TypedDict):
    seller_id: str | None
    name: str


class AmazonProductResponseProductRatingDistribution(TypedDict):
    stars: int
    percent: float


class AmazonProductResponseProductCustomersSayAspects(TypedDict):
    name: str
    """As Amazon labels it: "Sound quality", "Value for money"."""
    sentiment: str
    mentions: int | None
    """Reviews that mention it."""
    positive_mentions: int | None
    negative_mentions: int | None
    summary: str | None
    """Amazon's one-line summary of what reviews say about it."""


class AmazonProductResponseProductCustomersSay(TypedDict):
    summary: str
    """Amazon's AI summary of the reviews, as the page shows it."""
    aspects: list[AmazonProductResponseProductCustomersSayAspects]


class AmazonProductResponseProductBestSellersRank(TypedDict):
    rank: int
    category: str


class AmazonProductResponseProductIdentifiers(TypedDict):
    isbn_10: str | None
    isbn_13: str | None
    upc: str | None
    model_number: str | None


class AmazonProductResponseProductVariants(TypedDict):
    asin: str
    selected: bool
    attributes: dict[str, str]


class AmazonProductResponseProductFormats(TypedDict):
    name: str
    asin: str | None
    price_text: str | None
    """The price as the page prints it."""
    price: float | None
    selected: bool


class AmazonProductResponseProduct(TypedDict):
    asin: str
    title: str
    brand: str | None
    authors: list[str]
    url: str
    """Absolute URL."""
    price_text: str | None
    """The price as the page prints it."""
    price: float | None
    currency: str | None
    """ISO 4217 code, such as USD."""
    original_price_text: str | None
    original_price: float | None
    availability: str | None
    sold_by: AmazonProductResponseProductSoldBy | None
    ships_from: str | None
    delivery: str | None
    delivery_location: str | None
    rating: float | None
    ratings_count: int | None
    rating_distribution: list[AmazonProductResponseProductRatingDistribution] | None
    sales_volume: str | None
    """As Amazon prints it, "5K+ bought in past month"; null when the page shows none."""
    customers_say: AmazonProductResponseProductCustomersSay | None
    """The "Customers say" block: Amazon's summary of the reviews and the aspects they mention. Null when the page has none."""
    image_url: str | None
    images: list[str]
    bullets: list[str]
    description: str | None
    categories: list[str]
    best_sellers_rank: list[AmazonProductResponseProductBestSellersRank]
    specifications: dict[str, str]
    identifiers: AmazonProductResponseProductIdentifiers
    variants: list[AmazonProductResponseProductVariants]
    formats: list[AmazonProductResponseProductFormats]


class AmazonProductResponse(TypedDict):
    engine: Literal['amazon']
    """Always "amazon"."""
    family: Literal['ecommerce']
    """Always "ecommerce"."""
    query: AmazonProductResponseQuery
    """The request as resolved, with defaults filled in."""
    product: AmazonProductResponseProduct
    """The product page. Fields Amazon does not show are null or empty."""


class AmazonReviewsResponseQuery(TypedDict):
    asin: str
    country: str
    zip_code: str | None
    """The delivery location prices and delivery are for."""


class AmazonReviewsResponseProductRatingDistribution(TypedDict):
    stars: int
    percent: float


class AmazonReviewsResponseProduct(TypedDict):
    asin: str
    title: str
    rating: float | None
    ratings_count: int | None
    rating_distribution: list[AmazonReviewsResponseProductRatingDistribution] | None


class AmazonReviewsResponseResults(TypedDict):
    review_id: str
    title: str | None
    body: str | None
    rating: float | None
    author: str | None
    date: str | None
    """YYYY-MM-DD."""
    country: str | None
    verified_purchase: bool
    variant: str | None
    helpful_votes_count: int | None
    url: str
    """Absolute URL."""


class AmazonReviewsResponse(TypedDict):
    engine: Literal['amazon']
    """Always "amazon"."""
    family: Literal['ecommerce']
    """Always "ecommerce"."""
    query: AmazonReviewsResponseQuery
    """The request as resolved, with defaults filled in."""
    product: AmazonReviewsResponseProduct
    """asin, title, rating, ratings_count, rating_distribution."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[AmazonReviewsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Always null: the source shows one page."""


class AmazonOffersResponseQuery(TypedDict):
    asin: str
    country: str
    zip_code: str | None
    """The delivery location prices and delivery are for."""


class AmazonOffersResponseProduct(TypedDict):
    asin: str
    title: str | None
    rating: float | None
    ratings_count: int | None
    url: str
    """Absolute URL."""


class AmazonOffersResponseResultsSeller(TypedDict):
    seller_id: str | None
    name: str | None
    rating: float | None
    ratings_count: int | None
    positive_percent: float | None


class AmazonOffersResponseResults(TypedDict):
    position: int
    condition: str | None
    price_text: str | None
    """The price as the page prints it."""
    price: float | None
    currency: str | None
    """ISO 4217 code, such as USD."""
    original_price_text: str | None
    original_price: float | None
    delivery: str | None
    ships_from: str | None
    seller: AmazonOffersResponseResultsSeller


class AmazonOffersResponse(TypedDict):
    engine: Literal['amazon']
    """Always "amazon"."""
    family: Literal['ecommerce']
    """Always "ecommerce"."""
    query: AmazonOffersResponseQuery
    """The request as resolved, with defaults filled in."""
    product: AmazonOffersResponseProduct
    """asin, title, rating, ratings_count, url."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[AmazonOffersResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Always null: the source shows one page."""


class AmazonLookupResponseQuery(TypedDict):
    gtin: str
    country: str
    zip_code: str | None
    """The delivery location prices and delivery are for."""


class AmazonLookupResponseResultsCoupon(TypedDict):
    text: str
    price_text: str | None
    """The price as the page prints it."""
    price: float | None


class AmazonLookupResponseResultsOtherOffers(TypedDict):
    min_price_text: str
    min_price: float | None
    offers_count: int | None


class AmazonLookupResponseResults(TypedDict):
    position: int
    asin: str
    title: str
    url: str
    """Absolute URL."""
    price_text: str | None
    """The price as the page prints it."""
    price: float | None
    currency: str | None
    """ISO 4217 code, such as USD."""
    original_price_text: str | None
    original_price: float | None
    rating: float | None
    ratings_count: int | None
    badge: str | None
    sales_volume: str | None
    """As Amazon prints it, "1K+ bought in past month"."""
    image_url: str | None
    sponsored: bool
    """Paid placement. Only search keeps these; lookup and seller products drop them."""
    is_prime: bool | None
    """Amazon US only: true when the card offers Prime delivery, false when it shows delivery without Prime. Other marketplaces show no Prime marker, so this is null there, as it is for a card with no delivery."""
    delivery: str | None
    coupon: AmazonLookupResponseResultsCoupon | None
    other_offers: AmazonLookupResponseResultsOtherOffers | None
    """The card's "More Buying Choices" line: cheapest other offer and how many there are."""


class AmazonLookupResponse(TypedDict):
    engine: Literal['amazon']
    """Always "amazon"."""
    family: Literal['ecommerce']
    """Always "ecommerce"."""
    query: AmazonLookupResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[AmazonLookupResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Always null: the source shows one page."""


class AmazonSellerResponseQuery(TypedDict):
    seller_id: str
    country: str
    zip_code: str | None
    """The delivery location prices and delivery are for."""


class AmazonSellerResponseSellerRatingsLast30Days(TypedDict):
    rating: float | None
    ratings_count: int | None


class AmazonSellerResponseSellerRatingsLast90Days(TypedDict):
    rating: float | None
    ratings_count: int | None


class AmazonSellerResponseSellerRatingsLast12Months(TypedDict):
    rating: float | None
    ratings_count: int | None


class AmazonSellerResponseSellerRatingsLifetime(TypedDict):
    rating: float | None
    ratings_count: int | None


class AmazonSellerResponseSellerRatings(TypedDict):
    last_30_days: AmazonSellerResponseSellerRatingsLast30Days | None
    last_90_days: AmazonSellerResponseSellerRatingsLast90Days | None
    last_12_months: AmazonSellerResponseSellerRatingsLast12Months | None
    lifetime: AmazonSellerResponseSellerRatingsLifetime | None


class AmazonSellerResponseSellerRatingDistribution(TypedDict):
    stars: int
    percent: float


class AmazonSellerResponseSellerFeedback(TypedDict):
    rating: float | None
    text: str | None
    author: str | None
    date: str | None
    """YYYY-MM-DD."""


class AmazonSellerResponseSeller(TypedDict):
    seller_id: str
    name: str
    url: str
    """Absolute URL."""
    storefront_url: str
    """Absolute URL."""
    logo_url: str | None
    rating: float | None
    ratings_count: int | None
    positive_percent: float | None
    ratings: AmazonSellerResponseSellerRatings
    rating_distribution: list[AmazonSellerResponseSellerRatingDistribution] | None
    business_name: str | None
    business_address: str | None
    about: str | None
    feedback: list[AmazonSellerResponseSellerFeedback]


class AmazonSellerResponse(TypedDict):
    engine: Literal['amazon']
    """Always "amazon"."""
    family: Literal['ecommerce']
    """Always "ecommerce"."""
    query: AmazonSellerResponseQuery
    """The request as resolved, with defaults filled in."""
    seller: AmazonSellerResponseSeller
    """The seller page."""


class AmazonBestsellersResponseQuery(TypedDict):
    category: str
    node_id: str | None
    page: int
    country: str
    zip_code: str | None
    """The delivery location prices and delivery are for."""


class AmazonBestsellersResponseCategory(TypedDict):
    name: str | None
    category: str
    node_id: str | None


class AmazonBestsellersResponseSubcategories(TypedDict):
    name: str
    category: str
    node_id: str | None


class AmazonBestsellersResponseResults(TypedDict):
    rank: int
    asin: str
    title: str
    url: str
    """Absolute URL."""
    price_text: str | None
    """The price as the page prints it."""
    price: float | None
    currency: str | None
    """ISO 4217 code, such as USD."""
    rating: float | None
    ratings_count: int | None
    image_url: str | None


class AmazonBestsellersResponse(TypedDict):
    engine: Literal['amazon']
    """Always "amazon"."""
    family: Literal['ecommerce']
    """Always "ecommerce"."""
    query: AmazonBestsellersResponseQuery
    """The request as resolved, with defaults filled in."""
    category: AmazonBestsellersResponseCategory
    """The ranking: name, category, node_id."""
    subcategories: list[AmazonBestsellersResponseSubcategories]
    """Rankings one level down: name, category, node_id."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[AmazonBestsellersResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class AmazonCategoriesResponseQuery(TypedDict):
    category: str | None
    node_id: str | None
    country: str
    zip_code: str | None
    """The delivery location prices and delivery are for."""


class AmazonCategoriesResponseParent(TypedDict):
    name: str | None
    category: str | None
    node_id: str | None


class AmazonCategoriesResponseResults(TypedDict):
    name: str
    category: str
    node_id: str | None


class AmazonCategoriesResponse(TypedDict):
    engine: Literal['amazon']
    """Always "amazon"."""
    family: Literal['ecommerce']
    """Always "ecommerce"."""
    query: AmazonCategoriesResponseQuery
    """The request as resolved, with defaults filled in."""
    parent: AmazonCategoriesResponseParent
    """The node listed: name, category, node_id. All null at the top level."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[AmazonCategoriesResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Always null: the source shows one page."""


class ApSearchResponseQuery(TypedDict):
    q: str | None
    sort: str | None
    section: str | None
    topic: str | None
    page: int


class ApSearchResponseListing(TypedDict):
    title: str | None
    url: str
    """Absolute URL."""


class ApSearchResponseResultsAuthors(TypedDict):
    name: str
    url: str | None


class ApSearchResponseResultsImage(TypedDict):
    url: str
    """Absolute URL."""
    caption: str | None
    credit: str | None


class ApSearchResponseResults(TypedDict):
    position: int
    """1-based rank across pages (page 2 of a 10-per-page search starts at 11)."""
    article_id: str | None
    """The publisher's id for the article, when the listing has one."""
    title: str
    """Headline from the listing page."""
    url: str
    """Canonical article URL. Pass it to the same API's /article endpoint."""
    summary: str | None
    """Standfirst or teaser on the card."""
    published_at: str | None
    """ISO-8601 publish time."""
    updated_at: str | None
    """ISO-8601 time of the last update."""
    section: str | None
    """Section label on the card."""
    kicker: str | None
    """Kicker or subsection on the card."""
    authors: list[ApSearchResponseResultsAuthors]
    """name and url. Empty when the listing has no byline."""
    image: ApSearchResponseResultsImage | None
    """url, caption, credit."""
    content_type: str
    """Usually article."""
    premium: bool | None
    """Null when the listing does not say."""


class ApSearchResponse(TypedDict):
    engine: Literal['ap']
    """Always "ap"."""
    query: ApSearchResponseQuery
    """The request as resolved, with defaults filled in."""
    listing: ApSearchResponseListing
    """title and url of the page that was read."""
    family: Literal['news']
    """Always "news"."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Search hits for q. Null on a section or topic hub."""
    results: list[ApSearchResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class ApArticleResponseQuery(TypedDict):
    url: str
    """Absolute URL."""


class ApArticleResponseArticleAuthors(TypedDict):
    name: str
    url: str | None


class ApArticleResponseArticleImage(TypedDict):
    url: str
    """Absolute URL."""
    caption: str | None
    credit: str | None


class ApArticleResponseArticleRelated(TypedDict):
    title: str
    url: str
    """Absolute URL."""


class ApArticleResponseArticle(TypedDict):
    article_id: str | None
    title: str
    description: str | None
    url: str
    """Absolute URL."""
    language: str | None
    authors: list[ApArticleResponseArticleAuthors]
    published_at: str | None
    updated_at: str | None
    section: str | None
    subsection: str | None
    tags: list[str]
    image: ApArticleResponseArticleImage | None
    highlights: list[str]
    paragraphs: list[str]
    words_count: int
    reading_time_minutes: int
    access: str
    """free: no wall. metered: a free-article meter or registration wall. premium: subscribers only."""
    body_truncated: bool
    """True when the page carried only part of the story (paywall or meter)."""
    related: list[ApArticleResponseArticleRelated]


class ApArticleResponse(TypedDict):
    engine: Literal['ap']
    """Always "ap"."""
    family: Literal['news']
    """Always "news"."""
    query: ApArticleResponseQuery
    """The request as resolved, with defaults filled in."""
    article: ApArticleResponseArticle
    """The story."""


class BloombergSearchResponseQuery(TypedDict):
    q: str | None
    section: str | None
    sort: str | None
    type: str | None
    time: str | None
    page: int | None
    """Search pages are numbered; a section listing pages by cursor only, so its page is null."""


class BloombergSearchResponseListing(TypedDict):
    title: str | None
    url: str
    """Absolute URL."""


class BloombergSearchResponseResultsAuthors(TypedDict):
    name: str
    url: str | None


class BloombergSearchResponseResultsImage(TypedDict):
    url: str
    """Absolute URL."""
    caption: str | None
    credit: str | None


class BloombergSearchResponseResults(TypedDict):
    position: int
    """1-based rank across pages (page 2 of a 10-per-page search starts at 11)."""
    article_id: str | None
    """The publisher's id for the article, when the listing has one."""
    title: str
    """Headline from the listing page."""
    url: str
    """Canonical article URL. Pass it to the same API's /article endpoint."""
    summary: str | None
    """Standfirst or teaser on the card."""
    published_at: str | None
    """ISO-8601 publish time."""
    updated_at: str | None
    """ISO-8601 time of the last update."""
    section: str | None
    """Section label on the card."""
    kicker: str | None
    """Kicker or subsection on the card."""
    authors: list[BloombergSearchResponseResultsAuthors]
    """name and url. Empty when the listing has no byline."""
    image: BloombergSearchResponseResultsImage | None
    """url, caption, credit."""
    content_type: str
    """Usually article."""
    premium: bool | None
    """Null when the listing does not say."""


class BloombergSearchResponse(TypedDict):
    engine: Literal['bloomberg']
    """Always "bloomberg"."""
    query: BloombergSearchResponseQuery
    """The request as resolved, with defaults filled in."""
    listing: BloombergSearchResponseListing
    """title and url of the page that was read."""
    family: Literal['news']
    """Always "news"."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Search hits for q. Null on a section rail."""
    results: list[BloombergSearchResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class BloombergArticleResponseQuery(TypedDict):
    url: str
    """Absolute URL."""


class BloombergArticleResponseArticleAuthors(TypedDict):
    name: str
    url: str | None


class BloombergArticleResponseArticleImage(TypedDict):
    url: str
    """Absolute URL."""
    caption: str | None
    credit: str | None


class BloombergArticleResponseArticleRelated(TypedDict):
    title: str
    url: str
    """Absolute URL."""


class BloombergArticleResponseArticle(TypedDict):
    article_id: str | None
    title: str
    description: str | None
    url: str
    """Absolute URL."""
    language: str | None
    authors: list[BloombergArticleResponseArticleAuthors]
    published_at: str | None
    updated_at: str | None
    section: str | None
    subsection: str | None
    tags: list[str]
    image: BloombergArticleResponseArticleImage | None
    highlights: list[str]
    paragraphs: list[str]
    words_count: int
    reading_time_minutes: int
    access: str
    """free: no wall. metered: a free-article meter or registration wall. premium: subscribers only."""
    body_truncated: bool
    """True when the page carried only part of the story (paywall or meter)."""
    related: list[BloombergArticleResponseArticleRelated]


class BloombergArticleResponse(TypedDict):
    engine: Literal['bloomberg']
    """Always "bloomberg"."""
    family: Literal['news']
    """Always "news"."""
    query: BloombergArticleResponseQuery
    """The request as resolved, with defaults filled in."""
    article: BloombergArticleResponseArticle
    """The story."""


class ContactsResponseQuery(TypedDict):
    domain: str
    pages: int
    """Pages crawled at most, the home page included."""
    match_email_domain: bool


class ContactsResponsePages(TypedDict):
    url: str
    type: str


class ContactsResponseCompany(TypedDict):
    name: str | None
    legal_name: str | None
    description: str | None
    logo: str | None
    favicon: str | None
    founded: str | None
    country: str | None
    language: str | None


class ContactsResponseEmails(TypedDict):
    value: str
    type: str
    """generic: a role inbox such as info@ or sales@; personal: a named person's."""
    domain_match: bool
    """The email's domain is the site's own."""
    sources: list[str]
    """The crawled pages the value was found on."""


class ContactsResponsePhones(TypedDict):
    e164: str | None
    """E.164, when the number and the site's country make it certain."""
    raw: str
    """As the site prints it."""
    type: str
    country: str | None
    """ISO 3166-1 alpha-2."""
    sources: list[str]
    """The crawled pages the value was found on."""


class ContactsResponseSocial(TypedDict):
    network: str
    handle: str
    url: str
    sources: list[str]
    """The crawled pages the value was found on."""


class ContactsResponseAddresses(TypedDict):
    name: str | None
    street: str | None
    locality: str | None
    region: str | None
    postal_code: str | None
    country: str | None
    formatted: str
    sources: list[str]
    """The crawled pages the value was found on."""


class ContactsResponsePeople(TypedDict):
    name: str
    job_title: str | None
    email: str | None
    phone: str | None
    sources: list[str]
    """The crawled pages the value was found on."""


class ContactsResponse(TypedDict):
    engine: Literal['contacts']
    """Always "contacts"."""
    family: Literal['web']
    """Always "web"."""
    query: ContactsResponseQuery
    """The request as resolved, with defaults filled in."""
    domain: str
    """The host read."""
    url: str
    """The home page, after redirects."""
    pages: list[ContactsResponsePages]
    company: ContactsResponseCompany
    """name, legal_name, description, logo, favicon, founded, country (ISO 3166-1 alpha-2), and language; each null when the site does not say."""
    emails: list[ContactsResponseEmails]
    phones: list[ContactsResponsePhones]
    social: list[ContactsResponseSocial]
    addresses: list[ContactsResponseAddresses]
    people: list[ContactsResponsePeople]


class DomainResponseQuery(TypedDict):
    domain: str


class DomainResponseDomainDnsMx(TypedDict):
    exchange: str
    priority: int


class DomainResponseDomainDns(TypedDict):
    a: list[str]
    aaaa: list[str]
    mx: list[DomainResponseDomainDnsMx]
    ns: list[str]
    spf: str | None
    dmarc: str | None


class DomainResponseDomainProviders(TypedDict):
    email: str | None
    dns: str | None
    hosting: str | None


class DomainResponseDomainRegistration(TypedDict):
    registrar: str | None
    created_at: str | None
    updated_at: str | None
    expires_at: str | None
    statuses: list[str]


class DomainResponseDomainSite(TypedDict):
    reachable: bool
    status: int | None
    final_url: str | None
    title: str | None
    description: str | None
    language: str | None
    has_robots_txt: bool
    has_sitemap_xml: bool
    has_llms_txt: bool
    technologies: list[str]


class DomainResponseDomain(TypedDict):
    domain: str
    dns: DomainResponseDomainDns
    providers: DomainResponseDomainProviders
    registration: DomainResponseDomainRegistration | None
    site: DomainResponseDomainSite


class DomainResponse(TypedDict):
    engine: Literal['domain']
    """Always "domain"."""
    family: Literal['web']
    """Always "web"."""
    query: DomainResponseQuery
    """The request as resolved, with defaults filled in."""
    domain: DomainResponseDomain


class FacebookPageResponseQuery(TypedDict):
    page: str


class FacebookPageResponsePageSocialLinks(TypedDict):
    platform: str
    url: str
    """Absolute URL."""


class FacebookPageResponsePageRating(TypedDict):
    recommend_percent: int | None
    reviews_count: int | None


class FacebookPageResponsePageLatestPostMedia(TypedDict):
    type: str
    image: str | None
    """The photo, or the video's thumbnail."""
    video_url: str | None
    width: int | None
    height: int | None


class FacebookPageResponsePageLatestPostLink(TypedDict):
    url: str
    """Absolute URL."""
    title: str | None


class FacebookPageResponsePageLatestPostTopReactions(TypedDict):
    name: str
    count: int


class FacebookPageResponsePageLatestPostAuthor(TypedDict):
    profile_id: str
    name: str
    url: str | None


class FacebookPageResponsePageLatestPostSharedPostMedia(TypedDict):
    type: str
    image: str | None
    """The photo, or the video's thumbnail."""
    video_url: str | None
    width: int | None
    height: int | None


class FacebookPageResponsePageLatestPostSharedPostLink(TypedDict):
    url: str
    """Absolute URL."""
    title: str | None


class FacebookPageResponsePageLatestPostSharedPostAuthor(TypedDict):
    profile_id: str
    name: str
    url: str | None


class FacebookPageResponsePageLatestPostSharedPost(TypedDict):
    post_id: str
    url: str | None
    text: str | None
    media: list[FacebookPageResponsePageLatestPostSharedPostMedia]
    media_count: int
    link: FacebookPageResponsePageLatestPostSharedPostLink | None
    author: FacebookPageResponsePageLatestPostSharedPostAuthor


class FacebookPageResponsePageLatestPost(TypedDict):
    post_id: str
    url: str | None
    text: str | None
    published_at: str | None
    media: list[FacebookPageResponsePageLatestPostMedia]
    """One entry per photo or video; an album has one per item shown."""
    media_count: int
    """Photos and videos attached, an album's whole count."""
    link: FacebookPageResponsePageLatestPostLink | None
    """A shared link's address and title."""
    reactions_count: int | None
    top_reactions: list[FacebookPageResponsePageLatestPostTopReactions]
    """"Like", "Love", and the rest, most first."""
    comments_count: int | None
    shares_count: int | None
    video_views_count: int | None
    author: FacebookPageResponsePageLatestPostAuthor
    shared_post: FacebookPageResponsePageLatestPostSharedPost | None
    """The post this one shares, as it shows inside it; null when it shares none. A share with nothing added has null text of its own."""


class FacebookPageResponsePage(TypedDict):
    profile_id: str
    """The profile's id: facebook.com/<profile_id> opens it."""
    page_id: str | None
    """The Page's id, as the Ad Library knows it (the ads endpoint's page_id). Null for a person's profile."""
    name: str
    url: str
    """Absolute URL."""
    type: str
    """A Page (a brand, a business, a public figure's page) or a person's profile."""
    category: str | None
    """"Government organization", "Burger restaurant"."""
    bio: str | None
    verified: bool
    followers_count: int | None
    """As Facebook shows it: exact below 10,000, then rounded ("28M")."""
    following_count: int | None
    avatar: str | None
    cover_photo: str | None
    email: str | None
    phone: str | None
    address: str | None
    websites: list[str]
    social_links: list[FacebookPageResponsePageSocialLinks]
    """Instagram, X, YouTube and the rest, as the intro lists them."""
    price_range: str | None
    """"$$", as the intro shows it."""
    rating: FacebookPageResponsePageRating | None
    """Share of reviewers who recommend the business, and how many reviewed it."""
    intro: list[str]
    """The intro's other lines: "Founder and CEO at Meta", "Lives in Palo Alto, California"."""
    latest_post: FacebookPageResponsePageLatestPost | None
    """The newest post, pinned posts aside."""


class FacebookPageResponse(TypedDict):
    engine: Literal['facebook']
    """Always "facebook"."""
    family: Literal['social']
    """Always "social"."""
    query: FacebookPageResponseQuery
    """The request as resolved, with defaults filled in."""
    page: FacebookPageResponsePage


class FacebookPostsResponseQuery(TypedDict):
    page: str
    newer_than: str | None
    """Only items published at or after this time (ISO 8601, UTC) came back; null when unset."""


class FacebookPostsResponsePage(TypedDict):
    profile_id: str
    name: str
    url: str
    """Absolute URL."""


class FacebookPostsResponseResultsMedia(TypedDict):
    type: str
    image: str | None
    """The photo, or the video's thumbnail."""
    video_url: str | None
    width: int | None
    height: int | None


class FacebookPostsResponseResultsLink(TypedDict):
    url: str
    """Absolute URL."""
    title: str | None


class FacebookPostsResponseResultsTopReactions(TypedDict):
    name: str
    count: int


class FacebookPostsResponseResultsAuthor(TypedDict):
    profile_id: str
    name: str
    url: str | None


class FacebookPostsResponseResultsSharedPostMedia(TypedDict):
    type: str
    image: str | None
    """The photo, or the video's thumbnail."""
    video_url: str | None
    width: int | None
    height: int | None


class FacebookPostsResponseResultsSharedPostLink(TypedDict):
    url: str
    """Absolute URL."""
    title: str | None


class FacebookPostsResponseResultsSharedPostAuthor(TypedDict):
    profile_id: str
    name: str
    url: str | None


class FacebookPostsResponseResultsSharedPost(TypedDict):
    post_id: str
    url: str | None
    text: str | None
    media: list[FacebookPostsResponseResultsSharedPostMedia]
    media_count: int
    link: FacebookPostsResponseResultsSharedPostLink | None
    author: FacebookPostsResponseResultsSharedPostAuthor


class FacebookPostsResponseResults(TypedDict):
    position: int
    """Place in the timeline, newest first, from 1, counting on across pages."""
    post_id: str
    """Facebook's id for the post; url is its link."""
    url: str | None
    text: str | None
    """The post's text; null for a post with none."""
    published_at: str | None
    """When it was posted, ISO 8601 UTC."""
    media: list[FacebookPostsResponseResultsMedia]
    """Each photo or video shown: type, image, video_url, width, height. media_count counts an album's whole."""
    media_count: int
    """Photos and videos attached, an album's whole count."""
    link: FacebookPostsResponseResultsLink | None
    """A shared link or event: url, title."""
    reactions_count: int | None
    """All reactions; top_reactions splits them by type (Like, Love, Care, Haha, Wow, Sad, Angry), most first."""
    top_reactions: list[FacebookPostsResponseResultsTopReactions]
    """"Like", "Love", and the rest, most first."""
    comments_count: int | None
    """Comments, exact. shares_count is the share count."""
    shares_count: int | None
    video_views_count: int | None
    """A video's views when Facebook shows them."""
    author: FacebookPostsResponseResultsAuthor
    """profile_id, name, url."""
    shared_post: FacebookPostsResponseResultsSharedPost | None
    """The post a share shows: post_id, url, text, media, media_count, link, author. A share with nothing added has null text of its own."""


class FacebookPostsResponse(TypedDict):
    engine: Literal['facebook']
    """Always "facebook"."""
    family: Literal['social']
    """Always "social"."""
    query: FacebookPostsResponseQuery
    """The request as resolved, with defaults filled in."""
    page: FacebookPostsResponsePage
    """Whose posts these are: profile_id, name, url."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[FacebookPostsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class FacebookCommentsResponseQuery(TypedDict):
    post: str
    """The post's URL, as read."""


class FacebookCommentsResponsePostMedia(TypedDict):
    type: str
    image: str | None
    """The photo, or the video's thumbnail."""
    video_url: str | None
    width: int | None
    height: int | None


class FacebookCommentsResponsePostLink(TypedDict):
    url: str
    """Absolute URL."""
    title: str | None


class FacebookCommentsResponsePostTopReactions(TypedDict):
    name: str
    count: int


class FacebookCommentsResponsePostAuthor(TypedDict):
    profile_id: str
    name: str
    url: str | None


class FacebookCommentsResponsePostSharedPostMedia(TypedDict):
    type: str
    image: str | None
    """The photo, or the video's thumbnail."""
    video_url: str | None
    width: int | None
    height: int | None


class FacebookCommentsResponsePostSharedPostLink(TypedDict):
    url: str
    """Absolute URL."""
    title: str | None


class FacebookCommentsResponsePostSharedPostAuthor(TypedDict):
    profile_id: str
    name: str
    url: str | None


class FacebookCommentsResponsePostSharedPost(TypedDict):
    post_id: str
    url: str | None
    text: str | None
    media: list[FacebookCommentsResponsePostSharedPostMedia]
    media_count: int
    link: FacebookCommentsResponsePostSharedPostLink | None
    author: FacebookCommentsResponsePostSharedPostAuthor


class FacebookCommentsResponsePost(TypedDict):
    post_id: str
    url: str | None
    text: str | None
    published_at: str | None
    media: list[FacebookCommentsResponsePostMedia]
    """One entry per photo or video; an album has one per item shown."""
    media_count: int
    """Photos and videos attached, an album's whole count."""
    link: FacebookCommentsResponsePostLink | None
    """A shared link's address and title."""
    reactions_count: int | None
    top_reactions: list[FacebookCommentsResponsePostTopReactions]
    """"Like", "Love", and the rest, most first."""
    comments_count: int | None
    shares_count: int | None
    video_views_count: int | None
    author: FacebookCommentsResponsePostAuthor
    shared_post: FacebookCommentsResponsePostSharedPost | None
    """The post this one shares, as it shows inside it; null when it shares none. A share with nothing added has null text of its own."""


class FacebookCommentsResponseResultsAuthor(TypedDict):
    profile_id: str
    name: str
    url: str | None
    """Null for a person whose profile Facebook does not link."""
    avatar: str | None


class FacebookCommentsResponseResults(TypedDict):
    position: int
    """Place in Facebook's "most relevant" order, from 1."""
    comment_id: str
    """Facebook's id for the comment; url opens the post at it."""
    url: str | None
    """The comment's permalink."""
    author: FacebookCommentsResponseResultsAuthor
    """Who wrote it: profile_id, name, url, avatar."""
    text: str | None
    """The comment's text; null for a comment that is only a photo or sticker."""
    image: str | None
    """A photo or GIF attached to the comment."""
    published_at: str | None
    """When it was written, ISO 8601 UTC."""
    reactions_count: int | None
    """Reactions on the comment."""
    replies_count: int | None
    """Replies to it. Their text is not read."""


class FacebookCommentsResponse(TypedDict):
    engine: Literal['facebook']
    """Always "facebook"."""
    family: Literal['social']
    """Always "social"."""
    query: FacebookCommentsResponseQuery
    """The request as resolved, with defaults filled in."""
    post: FacebookCommentsResponsePost
    """The post itself, shaped as a Posts result: text, media, reactions, comments_count, author."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Comments on the post, replies included, as Facebook counts them. results holds the ten or so most relevant."""
    results: list[FacebookCommentsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class FacebookPostResponseQuery(TypedDict):
    post: str
    """The post's URL, as read."""


class FacebookPostResponsePostMedia(TypedDict):
    type: str
    image: str | None
    """The photo, or the video's thumbnail."""
    video_url: str | None
    width: int | None
    height: int | None


class FacebookPostResponsePostLink(TypedDict):
    url: str
    """Absolute URL."""
    title: str | None


class FacebookPostResponsePostTopReactions(TypedDict):
    name: str
    count: int


class FacebookPostResponsePostAuthor(TypedDict):
    profile_id: str
    name: str
    url: str | None


class FacebookPostResponsePostSharedPostMedia(TypedDict):
    type: str
    image: str | None
    """The photo, or the video's thumbnail."""
    video_url: str | None
    width: int | None
    height: int | None


class FacebookPostResponsePostSharedPostLink(TypedDict):
    url: str
    """Absolute URL."""
    title: str | None


class FacebookPostResponsePostSharedPostAuthor(TypedDict):
    profile_id: str
    name: str
    url: str | None


class FacebookPostResponsePostSharedPost(TypedDict):
    post_id: str
    url: str | None
    text: str | None
    media: list[FacebookPostResponsePostSharedPostMedia]
    media_count: int
    link: FacebookPostResponsePostSharedPostLink | None
    author: FacebookPostResponsePostSharedPostAuthor


class FacebookPostResponsePost(TypedDict):
    post_id: str
    url: str | None
    text: str | None
    published_at: str | None
    media: list[FacebookPostResponsePostMedia]
    """One entry per photo or video; an album has one per item shown."""
    media_count: int
    """Photos and videos attached, an album's whole count."""
    link: FacebookPostResponsePostLink | None
    """A shared link's address and title."""
    reactions_count: int | None
    top_reactions: list[FacebookPostResponsePostTopReactions]
    """"Like", "Love", and the rest, most first."""
    comments_count: int | None
    shares_count: int | None
    video_views_count: int | None
    author: FacebookPostResponsePostAuthor
    shared_post: FacebookPostResponsePostSharedPost | None
    """The post this one shares, as it shows inside it; null when it shares none. A share with nothing added has null text of its own."""


class FacebookPostResponse(TypedDict):
    engine: Literal['facebook']
    """Always "facebook"."""
    family: Literal['social']
    """Always "social"."""
    query: FacebookPostResponseQuery
    """The request as resolved, with defaults filled in."""
    post: FacebookPostResponsePost
    """Shaped as a Posts result: post_id, url, text, published_at, media, media_count, link, reactions_count, top_reactions, comments_count, shares_count, video_views_count, author, shared_post."""


class FacebookReelsResponseQuery(TypedDict):
    page: str


class FacebookReelsResponseResultsAuthor(TypedDict):
    profile_id: str
    name: str
    url: str | None


class FacebookReelsResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    reel_id: str
    """The reel's video id: facebook.com/reel/<reel_id> opens it."""
    url: str
    """The reel's page."""
    text: str | None
    """The caption."""
    published_at: str | None
    """ISO 8601 UTC."""
    duration_ms: int | None
    """Length in milliseconds."""
    cover: str | None
    """The cover image."""
    video_url: str | None
    """The video file."""
    views_count: int | None
    """Views; null where Facebook shows none."""
    likes_count: int | None
    """Likes; null where Facebook shows none."""
    comments_count: int | None
    """Comments; null where Facebook shows none."""
    shares_count: int | None
    """Shares; null where Facebook shows none."""
    author: FacebookReelsResponseResultsAuthor
    """profile_id, name, url."""


class FacebookReelsResponse(TypedDict):
    engine: Literal['facebook']
    """Always "facebook"."""
    family: Literal['social']
    """Always "social"."""
    query: FacebookReelsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[FacebookReelsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class GlassdoorJobsResponseQuery(TypedDict):
    q: str
    location: str | None
    workplace_type: str | None
    job_type: str | None
    posted: str | None
    page: int


class GlassdoorJobsResponseResultsSalary(TypedDict):
    min: float | None
    max: float | None
    median: float | None
    """Only boards that publish a midpoint fill this."""
    currency: str | None
    """ISO 4217 code, such as USD."""
    period: str | None
    source: str | None


class GlassdoorJobsResponseResults(TypedDict):
    position: int
    """1-based rank across pages."""
    job_id: str
    title: str
    company: str
    location: str | None
    workplace_type: str | None
    job_type: str | None
    """As Glassdoor words it, such as Full-time."""
    salary_text: str | None
    """The pay as the card shows it."""
    salary: GlassdoorJobsResponseResultsSalary | None
    rating: float | None
    """The employer's overall rating, 1 to 5."""
    posted_age: str | None
    """The card's age label, such as 7d."""
    posted_at: str | None
    """The day it was posted, from Glassdoor's age in days (midnight UTC)."""
    snippet: str | None
    skills: list[str]
    employer_id: str | None
    company_logo: str | None
    easy_apply: bool | None
    url: str
    """Absolute URL."""
    apply_url: str
    """Absolute URL."""


class GlassdoorJobsResponse(TypedDict):
    engine: Literal['glassdoor']
    """Always "glassdoor"."""
    family: Literal['jobs']
    """Always "jobs"."""
    query: GlassdoorJobsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Jobs Glassdoor matched for the search, from the results heading."""
    results: list[GlassdoorJobsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class GlassdoorJobResponseQuery(TypedDict):
    job_id: str


class GlassdoorJobResponseJobSalary(TypedDict):
    min: float | None
    max: float | None
    median: float | None
    """Only boards that publish a midpoint fill this."""
    currency: str | None
    """ISO 4217 code, such as USD."""
    period: str | None
    source: str | None


class GlassdoorJobResponseJobCoordinates(TypedDict):
    latitude: float
    longitude: float


class GlassdoorJobResponseJobHighlights(TypedDict):
    qualifications: list[str]
    responsibilities: list[str]
    benefits: list[str]


class GlassdoorJobResponseJob(TypedDict):
    job_id: str
    title: str
    company: str
    location: str | None
    workplace_type: str | None
    remote: bool
    salary_text: str | None
    salary: GlassdoorJobResponseJobSalary | None
    job_type: str | None
    posted_at: str | None
    valid_through: str | None
    company_logo: str | None
    company_url: str | None
    industry: str | None
    education: str | None
    experience_months: float | None
    skills: list[str]
    coordinates: GlassdoorJobResponseJobCoordinates | None
    direct_apply: bool | None
    url: str
    """Absolute URL."""
    apply_url: str
    """Absolute URL."""
    highlights: GlassdoorJobResponseJobHighlights
    """Bullet points grouped by the heading they sit under in the description."""
    paragraphs: list[str]
    """The description, one paragraph or bullet per entry."""


class GlassdoorJobResponse(TypedDict):
    engine: Literal['glassdoor']
    """Always "glassdoor"."""
    family: Literal['jobs']
    """Always "jobs"."""
    query: GlassdoorJobResponseQuery
    """The request as resolved, with defaults filled in."""
    job: GlassdoorJobResponseJob
    """The listing."""


class GlassdoorCompaniesResponseQuery(TypedDict):
    q: str


class GlassdoorCompaniesResponseResults(TypedDict):
    position: int
    employer_id: str
    name: str
    slug: str
    """Feeds the slug parameter. Glassdoor rejects a URL whose slug differs."""
    logo: str | None
    rating: float | None
    reviews_count: int | None
    salaries_count: int | None
    jobs_count: int | None
    url: str
    """Absolute URL."""


class GlassdoorCompaniesResponse(TypedDict):
    engine: Literal['glassdoor']
    """Always "glassdoor"."""
    family: Literal['companies']
    """Always "companies"."""
    query: GlassdoorCompaniesResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[GlassdoorCompaniesResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


class GlassdoorCompanyResponseQuery(TypedDict):
    employer_id: str
    slug: str


class GlassdoorCompanyResponseCompanyRatings(TypedDict):
    overall: float | None
    """1 to 5."""
    career_opportunities: float | None
    """1 to 5."""
    compensation_and_benefits: float | None
    """1 to 5."""
    culture_and_values: float | None
    """1 to 5."""
    diversity_and_inclusion: float | None
    """1 to 5."""
    senior_management: float | None
    """1 to 5."""
    work_life_balance: float | None
    """1 to 5."""
    recommend_to_friend_percent: float | None
    """Percent of reviewers, 0 to 100."""
    ceo_approval_percent: float | None
    """Percent of reviewers, 0 to 100."""
    business_outlook_percent: float | None
    """Percent of reviewers, 0 to 100."""


class GlassdoorCompanyResponseCompanyCeo(TypedDict):
    name: str
    title: str | None
    photo: str | None


class GlassdoorCompanyResponseCompanyRatingDistributionOverall(TypedDict):
    stars: int
    reviews_count: int
    percent: float


class GlassdoorCompanyResponseCompanyRatingDistributionCareerOpportunities(TypedDict):
    stars: int
    reviews_count: int
    percent: float


class GlassdoorCompanyResponseCompanyRatingDistributionCompensationAndBenefits(TypedDict):
    stars: int
    reviews_count: int
    percent: float


class GlassdoorCompanyResponseCompanyRatingDistributionCultureAndValues(TypedDict):
    stars: int
    reviews_count: int
    percent: float


class GlassdoorCompanyResponseCompanyRatingDistributionDiversityAndInclusion(TypedDict):
    stars: int
    reviews_count: int
    percent: float


class GlassdoorCompanyResponseCompanyRatingDistributionSeniorManagement(TypedDict):
    stars: int
    reviews_count: int
    percent: float


class GlassdoorCompanyResponseCompanyRatingDistributionWorkLifeBalance(TypedDict):
    stars: int
    reviews_count: int
    percent: float


class GlassdoorCompanyResponseCompanyRatingDistributionRecommendToFriend(TypedDict):
    answer: str
    reviews_count: int
    percent: float


class GlassdoorCompanyResponseCompanyRatingDistribution(TypedDict):
    overall: list[GlassdoorCompanyResponseCompanyRatingDistributionOverall] | None
    career_opportunities: list[GlassdoorCompanyResponseCompanyRatingDistributionCareerOpportunities] | None
    compensation_and_benefits: list[GlassdoorCompanyResponseCompanyRatingDistributionCompensationAndBenefits] | None
    culture_and_values: list[GlassdoorCompanyResponseCompanyRatingDistributionCultureAndValues] | None
    diversity_and_inclusion: list[GlassdoorCompanyResponseCompanyRatingDistributionDiversityAndInclusion] | None
    senior_management: list[GlassdoorCompanyResponseCompanyRatingDistributionSeniorManagement] | None
    work_life_balance: list[GlassdoorCompanyResponseCompanyRatingDistributionWorkLifeBalance] | None
    recommend_to_friend: list[GlassdoorCompanyResponseCompanyRatingDistributionRecommendToFriend] | None


class GlassdoorCompanyResponseCompanyLatestReviewsRatings(TypedDict):
    career_opportunities: float | None
    """1 to 5."""
    compensation_and_benefits: float | None
    """1 to 5."""
    culture_and_values: float | None
    """1 to 5."""
    diversity_and_inclusion: float | None
    """1 to 5."""
    senior_management: float | None
    """1 to 5."""
    work_life_balance: float | None
    """1 to 5."""


class GlassdoorCompanyResponseCompanyLatestReviews(TypedDict):
    review_id: str
    title: str | None
    pros: str | None
    cons: str | None
    advice: str | None
    rating: float | None
    """1 to 5."""
    ratings: GlassdoorCompanyResponseCompanyLatestReviewsRatings
    job_title: str | None
    location: str | None
    employment_status: str | None
    current_employee: bool | None
    helpful_votes_count: int | None
    employer_responded: bool
    date: str | None


class GlassdoorCompanyResponseCompany(TypedDict):
    employer_id: str
    name: str
    legal_name: str | None
    slug: str
    logo: str | None
    website: str | None
    headquarters: str | None
    size: str | None
    """Employee count as Glassdoor words it."""
    industry: str | None
    sector: str | None
    description: str | None
    ratings: GlassdoorCompanyResponseCompanyRatings
    ceo: GlassdoorCompanyResponseCompanyCeo | None
    rating_distribution: GlassdoorCompanyResponseCompanyRatingDistribution
    reviews_count: int | None
    rated_reviews_count: int | None
    salaries_count: int | None
    latest_reviews: list[GlassdoorCompanyResponseCompanyLatestReviews]
    """The newest reviews the profile shows, usually three."""
    url: str
    """Absolute URL."""


class GlassdoorCompanyResponse(TypedDict):
    engine: Literal['glassdoor']
    """Always "glassdoor"."""
    family: Literal['companies']
    """Always "companies"."""
    query: GlassdoorCompanyResponseQuery
    """The request as resolved, with defaults filled in."""
    company: GlassdoorCompanyResponseCompany
    """The employer, its ratings, and its newest reviews."""


class GlassdoorSalariesResponseQuery(TypedDict):
    employer_id: str
    slug: str
    page: int
    location: str | None


class GlassdoorSalariesResponseEmployer(TypedDict):
    employer_id: str
    name: str | None


class GlassdoorSalariesResponseLocations(TypedDict):
    location_id: str
    """Glassdoor's location id, such as IS2280 (a state) or IC2671300 (a city)."""
    name: str
    type: str


class GlassdoorSalariesResponseResultsBasePay(TypedDict):
    p10: float | None
    p25: float | None
    p50: float | None
    p75: float | None
    p90: float | None


class GlassdoorSalariesResponseResultsTotalPay(TypedDict):
    p10: float | None
    p25: float | None
    p50: float | None
    p75: float | None
    p90: float | None


class GlassdoorSalariesResponseResults(TypedDict):
    position: int
    job_title: str
    job_title_id: str | None
    salaries_count: int | None
    currency: str | None
    period: Literal['year']
    base_pay: GlassdoorSalariesResponseResultsBasePay
    total_pay: GlassdoorSalariesResponseResultsTotalPay
    last_reported_at: str | None


class GlassdoorSalariesResponse(TypedDict):
    engine: Literal['glassdoor']
    """Always "glassdoor"."""
    family: Literal['companies']
    """Always "companies"."""
    query: GlassdoorSalariesResponseQuery
    """The request as resolved, with defaults filled in."""
    employer: GlassdoorSalariesResponseEmployer
    """employer_id and name."""
    location: str | None
    """Where the figures are for: the location asked for, else the employer's home country."""
    locations: list[GlassdoorSalariesResponseLocations]
    """States and cities Glassdoor links from this page: location_id, name, type. Pass one as location."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Job titles with reported pay at this employer and location."""
    results: list[GlassdoorSalariesResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


GoogleAdsAdsResponseQuery = TypedDict('GoogleAdsAdsResponseQuery', {'advertiser_id': 'str | None', 'domain': 'str | None', 'region': 'str | None', 'format': 'str | None', 'from': 'str | None', 'to': 'str | None'})


class GoogleAdsAdsResponseTotalRange(TypedDict):
    min: int
    max: int


class GoogleAdsAdsResponseResults(TypedDict):
    position: int
    creative_id: str
    """The ad's id in the Center, CR followed by 20 digits."""
    url: str
    """The ad in the Ads Transparency Center."""
    advertiser_id: str
    """Who ran it, AR followed by 20 digits."""
    advertiser_name: str | None
    """The advertiser's verified name."""
    format: str | None
    """`text`, `image`, or `video`, as the Center files it. Google keeps a text ad as a picture of it."""
    first_shown_at: str | None
    """When Google first showed it, ISO 8601 UTC."""
    last_shown_at: str | None
    """When Google last showed it, ISO 8601 UTC."""
    image: str | None
    """The ad, or a picture of it, when the Center keeps one."""
    width: int | None
    """The picture's width, px."""
    height: int | None
    """The picture's height, px."""
    preview_url: str | None
    """The script the Center draws a video or interactive ad with, when it keeps no picture."""


class GoogleAdsAdsResponse(TypedDict):
    engine: Literal['google_ads_transparency']
    """Always "google_ads_transparency"."""
    family: Literal['ads']
    """Always "ads"."""
    query: GoogleAdsAdsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """The lower end of the Center's count of matching ads."""
    total_range: GoogleAdsAdsResponseTotalRange | None
    """{ min, max }: the Center's count, which it gives as a range such as 8000 to 9000."""
    results: list[GoogleAdsAdsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class GoogleAdsAdvertisersResponseQuery(TypedDict):
    q: str


class GoogleAdsAdvertisersResponseResultsAdsCount(TypedDict):
    min: int
    max: int


class GoogleAdsAdvertisersResponseResults(TypedDict):
    position: int
    advertiser_id: str
    """AR followed by 20 digits; send it to Ads as advertiser_id."""
    name: str
    """The advertiser's verified name."""
    country: str | None
    """Where the advertiser is based, ISO 3166-1 alpha-2."""
    ads_count: GoogleAdsAdvertisersResponseResultsAdsCount | None
    """{ min, max }: how many ads the Center holds for it, as the range Google gives."""
    url: str
    """The advertiser's page in the Center."""


class GoogleAdsAdvertisersResponse(TypedDict):
    engine: Literal['google_ads_transparency']
    """Always "google_ads_transparency"."""
    family: Literal['ads']
    """Always "ads"."""
    query: GoogleAdsAdvertisersResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[GoogleAdsAdvertisersResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


class GoogleAiModeResponseQuery(TypedDict):
    q: str
    country: str


class GoogleAiModeResponseAnswerCitations(TypedDict):
    position: int
    title: str | None
    url: str | None
    """Null when the page names only the site, or a Google link did not resolve."""
    domain: str | None


class GoogleAiModeResponseAnswer(TypedDict):
    text: str
    citations: list[GoogleAiModeResponseAnswerCitations]


class GoogleAiModeResponse(TypedDict):
    engine: Literal['google_ai_mode']
    """Always "google_ai_mode"."""
    family: Literal['ai']
    """Always "ai"."""
    query: GoogleAiModeResponseQuery
    """The request as resolved, with defaults filled in."""
    answer: GoogleAiModeResponseAnswer
    """The reply and its sources."""


class GoogleAiOverviewResponseQuery(TypedDict):
    q: str
    country: str


class GoogleAiOverviewResponseAnswerCitations(TypedDict):
    position: int
    title: str | None
    url: str | None
    """Null when the page names only the site, or a Google link did not resolve."""
    domain: str | None


class GoogleAiOverviewResponseAnswer(TypedDict):
    text: str
    citations: list[GoogleAiOverviewResponseAnswerCitations]


class GoogleAiOverviewResponse(TypedDict):
    engine: Literal['google_ai_overview']
    """Always "google_ai_overview"."""
    family: Literal['ai']
    """Always "ai"."""
    query: GoogleAiOverviewResponseQuery
    """The request as resolved, with defaults filled in."""
    answer: GoogleAiOverviewResponseAnswer | None
    """The AI Overview, or null when Google showed none for the search."""


class GoogleMapsSearchResponseQuery(TypedDict):
    q: str
    country: str
    latitude: float | None
    longitude: float | None
    zoom: float | None
    places: int | None
    """Places asked for, 1 to 120; null for one scroll of the list."""


class GoogleMapsSearchResponseResultsActionLinks(TypedDict):
    label: str
    url: str
    """Absolute URL."""


class GoogleMapsSearchResponseResults(TypedDict):
    position: int
    title: str
    place_id: str | None
    data_id: str | None
    """Maps feature id, e.g. 0x876c7435bf9c31b3:0xc3f2ee6ae4a3fedf."""
    cid: str | None
    """The feature id's second half in decimal: the ?cid= in maps.google.com links."""
    latitude: float | None
    longitude: float | None
    rating: float | None
    reviews_count: int | None
    category: str | None
    price: str | None
    address: str | None
    open_state: str | None
    """As Maps words it, e.g. "Open · Closes 8 PM" or "Open 24 hours"."""
    phone: str | None
    website: str | None
    description: str | None
    wheelchair_accessible: bool | None
    action_links: list[GoogleMapsSearchResponseResultsActionLinks] | None
    thumbnail: str | None
    sponsored: bool | None
    url: str | None


class GoogleMapsSearchResponse(TypedDict):
    engine: Literal['google_maps']
    """Always "google_maps"."""
    family: Literal['local']
    """Always "local"."""
    query: GoogleMapsSearchResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[GoogleMapsSearchResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


class GoogleMapsAreaResponseQuery(TypedDict):
    q: str
    country: str
    latitude: float
    longitude: float
    radius_km: float
    """Half the side of the square searched, km."""


class GoogleMapsAreaResponseArea(TypedDict):
    north: float
    south: float
    east: float
    west: float


class GoogleMapsAreaResponseTiles(TypedDict):
    searched: int
    """Map tiles searched: 1, then 4 more for each tile whose list was full, up to 21."""
    failed: int
    """Tiles that did not load; their places are missing."""


class GoogleMapsAreaResponseResultsActionLinks(TypedDict):
    label: str
    url: str
    """Absolute URL."""


class GoogleMapsAreaResponseResults(TypedDict):
    position: int
    title: str
    place_id: str | None
    data_id: str | None
    """Maps feature id, e.g. 0x876c7435bf9c31b3:0xc3f2ee6ae4a3fedf."""
    cid: str | None
    """The feature id's second half in decimal: the ?cid= in maps.google.com links."""
    latitude: float | None
    longitude: float | None
    rating: float | None
    reviews_count: int | None
    category: str | None
    price: str | None
    address: str | None
    open_state: str | None
    """As Maps words it, e.g. "Open · Closes 8 PM" or "Open 24 hours"."""
    phone: str | None
    website: str | None
    description: str | None
    wheelchair_accessible: bool | None
    action_links: list[GoogleMapsAreaResponseResultsActionLinks] | None
    thumbnail: str | None
    sponsored: bool | None
    url: str | None


class GoogleMapsAreaResponse(TypedDict):
    engine: Literal['google_maps']
    """Always "google_maps"."""
    family: Literal['local']
    """Always "local"."""
    query: GoogleMapsAreaResponseQuery
    """The request as resolved, with defaults filled in."""
    area: GoogleMapsAreaResponseArea
    """The square searched: north, south, east, west. Only places inside it are returned."""
    tiles: GoogleMapsAreaResponseTiles
    """searched: map tiles searched, 1 to 21. failed: tiles that did not load, whose places are missing."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[GoogleMapsAreaResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


class GoogleMapsPlaceResponseQuery(TypedDict):
    place_id: str
    country: str


class GoogleMapsPlaceResponsePlaceRatingDistribution(TypedDict):
    stars: int
    reviews_count: int
    percent: float


class GoogleMapsPlaceResponsePlaceHours(TypedDict):
    day: str
    hours: str


class GoogleMapsPlaceResponsePlaceReviewTopics(TypedDict):
    topic: str
    mentions: int


class GoogleMapsPlaceResponsePlaceReviewsOwnerResponse(TypedDict):
    text: str
    date_text: str | None
    """Relative, as Google shows it: "a month ago"."""
    published_at: str | None
    """When, counted back from date_text; estimated to published_precision."""
    published_precision: str | None


class GoogleMapsPlaceResponsePlaceReviews(TypedDict):
    review_id: str
    author: str
    author_url: str | None
    local_guide: bool
    author_reviews_count: int | None
    rating: float | None
    date_text: str | None
    """Relative, as Google shows it: "a month ago"."""
    published_at: str | None
    """When, counted back from date_text; estimated to published_precision."""
    published_precision: str | None
    text: str | None
    owner_response: GoogleMapsPlaceResponsePlaceReviewsOwnerResponse | None


class GoogleMapsPlaceResponsePlace(TypedDict):
    view: str
    """The view of Maps Google served. The limited view leaves out review counts, the rating histogram, review topics, reviews, and most of the week's hours."""
    title: str
    place_id: str | None
    data_id: str | None
    """Maps feature id, e.g. 0x876c7435bf9c31b3:0xc3f2ee6ae4a3fedf."""
    cid: str | None
    """The feature id's second half in decimal: the ?cid= in maps.google.com links."""
    latitude: float | None
    longitude: float | None
    rating: float | None
    reviews_count: int | None
    rating_distribution: list[GoogleMapsPlaceResponsePlaceRatingDistribution] | None
    category: str | None
    price: str | None
    address: str | None
    located_in: str | None
    plus_code: str | None
    phone: str | None
    phone_e164: str | None
    """E.164 from Google's tel: link, e.g. +17209947132."""
    website: str | None
    hours: list[GoogleMapsPlaceResponsePlaceHours]
    attributes: list[str]
    wheelchair_accessible: bool | None
    review_topics: list[GoogleMapsPlaceResponsePlaceReviewTopics]
    reviews: list[GoogleMapsPlaceResponsePlaceReviews]
    thumbnail: str | None
    url: str | None


class GoogleMapsPlaceResponse(TypedDict):
    engine: Literal['google_maps']
    """Always "google_maps"."""
    family: Literal['local']
    """Always "local"."""
    query: GoogleMapsPlaceResponseQuery
    """The request as resolved, with defaults filled in."""
    place: GoogleMapsPlaceResponsePlace
    """The business. Fields Google did not show are null or empty."""


class GoogleMapsContactsResponseQuery(TypedDict):
    q: str
    location: str
    """Where to search, as text: a city and its country."""


class GoogleMapsContactsResponseResultsSocial(TypedDict):
    network: str
    url: str
    """Absolute URL."""


class GoogleMapsContactsResponseResults(TypedDict):
    position: int
    """Rank in the Maps list, from 1."""
    title: str
    """The business name."""
    place_id: str | None
    """Google place id; send it to Place Details."""
    cid: str | None
    """The ?cid= in maps.google.com links."""
    latitude: float | None
    """Then longitude."""
    longitude: float | None
    rating: float | None
    """Average stars."""
    reviews_count: int | None
    """Reviews on Maps."""
    category: str | None
    """The main category."""
    categories: list[str]
    """Every category the listing names."""
    address: str | None
    """The full address."""
    phone: str | None
    """The phone on the Maps listing."""
    website: str | None
    """The website on the listing."""
    domain: str | None
    """The website's domain."""
    emails: list[str]
    """Emails found on the website, lowercased."""
    phones: list[str]
    """Other phone numbers found on the website."""
    social: list[GoogleMapsContactsResponseResultsSocial]
    """Profiles linked from the website: network (facebook, instagram, linkedin, x, tiktok, youtube) and url."""
    url: str | None
    """The place on Google Maps."""


class GoogleMapsContactsResponse(TypedDict):
    engine: Literal['google_maps']
    """Always "google_maps"."""
    family: Literal['local']
    """Always "local"."""
    query: GoogleMapsContactsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[GoogleMapsContactsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


class GoogleNewsResponseQuery(TypedDict):
    q: str | None
    when: str | None
    topic: str | None
    topic_token: str | None
    section_token: str | None
    location: str | None
    story_token: str | None
    publication_token: str | None
    language: str
    country: str
    page: int


class GoogleNewsResponseResultsSource(TypedDict):
    name: str
    domain: str | None
    icon: str | None
    publication_token: str | None
    """Feeds the publication_token parameter."""


class GoogleNewsResponseResultsStory(TypedDict):
    title: str | None
    story_token: str | None
    """Feeds the story_token parameter (Full Coverage). Some search storylines have none."""


class GoogleNewsResponseResultsRelatedSource(TypedDict):
    name: str
    domain: str | None
    icon: str | None
    publication_token: str | None
    """Feeds the publication_token parameter."""


class GoogleNewsResponseResultsRelated(TypedDict):
    title: str
    url: str
    """Publisher URL, or the Google News link when Google only gives a token."""
    google_url: str
    """Absolute URL."""
    source: GoogleNewsResponseResultsRelatedSource
    published_at: str | None
    """ISO 8601, UTC."""
    image_url: str | None
    authors: list[str]


class GoogleNewsResponseResults(TypedDict):
    position: int
    title: str
    url: str
    """Publisher URL, or the Google News link when Google only gives a token."""
    google_url: str
    """Absolute URL."""
    source: GoogleNewsResponseResultsSource
    published_at: str | None
    """ISO 8601, UTC."""
    image_url: str | None
    authors: list[str]
    story: GoogleNewsResponseResultsStory | None
    related: list[GoogleNewsResponseResultsRelated]
    """Other coverage Google groups under the same story."""


class GoogleNewsResponseSections(TypedDict):
    title: str
    section_token: str


class GoogleNewsResponseRelatedTopics(TypedDict):
    title: str
    topic_token: str


class GoogleNewsResponse(TypedDict):
    engine: Literal['google_news']
    """Always "google_news"."""
    family: Literal['news']
    """Always "news"."""
    query: GoogleNewsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""
    title: str | None
    """The page heading, such as World. Null on search."""
    results: list[GoogleNewsResponseResults]
    """This page of results. Item shape is below."""
    sections: list[GoogleNewsResponseSections]
    """Sub-sections the page links to, with their section_token."""
    related_topics: list[GoogleNewsResponseRelatedTopics]
    """Topics the page links to, with their topic_token."""


GoogleSearchResponseQuery = TypedDict('GoogleSearchResponseQuery', {'q': 'str', 'language': 'str', 'country': 'str', 'when': 'str | None', 'from': 'str | None', 'to': 'str | None', 'page': 'int'})


class GoogleSearchResponseResultsSitelinks(TypedDict):
    title: str
    url: str
    """Absolute URL."""


class GoogleSearchResponseResults(TypedDict):
    position: int
    """1-based rank across pages (page 2 starts at 11)."""
    title: str
    """Organic title."""
    url: str
    """Destination URL, resolved from Google's redirect link."""
    source: str | None
    """Site name Google shows, e.g. Wikipedia."""
    displayed_url: str | None
    """Breadcrumb shown on the SERP. Null on video results, which show views and age there."""
    date: str | None
    """Date Google prints before the snippet."""
    published_at: str | None
    """`date` as ISO 8601 UTC; an age is counted back from the request time."""
    published_precision: str | None
    snippet: str | None
    """SERP snippet text."""
    duration: str | None
    """A video result's length, e.g. 10:42. Null on other results."""
    sitelinks: list[GoogleSearchResponseResultsSitelinks] | None
    """Links under the result: { title, url }."""


class GoogleSearchResponseKnowledgeGraphDescriptionSource(TypedDict):
    title: str
    url: str
    """Absolute URL."""


class GoogleSearchResponseKnowledgeGraph(TypedDict):
    title: str
    type: str | None
    description: str | None
    description_source: GoogleSearchResponseKnowledgeGraphDescriptionSource | None
    facts: dict[str, str]
    """Each fact the panel lists, by its label."""


class GoogleSearchResponseAiOverviewSources(TypedDict):
    title: str
    url: str
    """Absolute URL."""


class GoogleSearchResponseAiOverview(TypedDict):
    text: str
    sources: list[GoogleSearchResponseAiOverviewSources]


class GoogleSearchResponseLocalResults(TypedDict):
    position: int
    name: str
    rating: float | None
    reviews_count: int | None
    price: str | None
    type: str | None
    address: str | None
    snippet: str | None


class GoogleSearchResponseVideos(TypedDict):
    position: int
    title: str
    url: str
    """Absolute URL."""
    platform: str | None
    channel: str | None
    date: str | None
    published_at: str | None
    """`date` as ISO 8601 UTC; an age is counted back from the request time."""
    published_precision: str | None
    duration: str | None


class GoogleSearchResponse(TypedDict):
    engine: Literal['google_search']
    """Always "google_search"."""
    family: Literal['search']
    """Always "search"."""
    query: GoogleSearchResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""
    results: list[GoogleSearchResponseResults]
    """This page of results. Item shape is below."""
    knowledge_graph: GoogleSearchResponseKnowledgeGraph | None
    """The panel beside the results: title, type, description, description_source, facts."""
    ai_overview: GoogleSearchResponseAiOverview | None
    """Google's AI Overview when the results page comes with one: text and sources[] ({ title, url }). Null otherwise."""
    people_also_ask: list[str] | None
    """Questions in the People also ask box."""
    related_searches: list[str] | None
    """Searches Google suggests at the bottom."""
    local_results: list[GoogleSearchResponseLocalResults] | None
    """The local pack: name, rating, reviews_count, price, type, address."""
    videos: list[GoogleSearchResponseVideos] | None
    """The video carousel: position, title, url, platform, channel, date, duration."""


class GoogleTrendsResponseQuery(TypedDict):
    keywords: list[str]
    geo: str | None
    date: str
    search_type: str
    category: int | None
    """Trends category id, such as 71 for Food & Drink; null for all categories."""


class GoogleTrendsResponseInterestOverTimeTimelineValues(TypedDict):
    keyword: str
    value: int | None
    """0 to 100; null where Trends has no data for this keyword."""


class GoogleTrendsResponseInterestOverTimeTimeline(TypedDict):
    time: str
    """Start of the period as ISO 8601 UTC."""
    label: str
    """The period as Trends prints it, e.g. "Nov 30 – Dec 6, 2025"."""
    partial: bool
    """True for a period still in progress, whose value can still change."""
    values: list[GoogleTrendsResponseInterestOverTimeTimelineValues]


class GoogleTrendsResponseInterestOverTimeAverages(TypedDict):
    keyword: str
    value: int | None
    """0 to 100; null where Trends has no data for this keyword."""


class GoogleTrendsResponseInterestOverTime(TypedDict):
    timeline: list[GoogleTrendsResponseInterestOverTimeTimeline]
    averages: list[GoogleTrendsResponseInterestOverTimeAverages] | None
    """Each keyword's average over the range, when Trends gives one (comparisons over a fixed range)."""


class GoogleTrendsResponseInterestByRegionRegionsValues(TypedDict):
    keyword: str
    value: int | None
    """0 to 100; null where Trends has no data for this keyword."""


class GoogleTrendsResponseInterestByRegionRegions(TypedDict):
    geo_code: str
    """ISO 3166 code, e.g. "US" or "US-CA"; a metro code for metros."""
    name: str
    values: list[GoogleTrendsResponseInterestByRegionRegionsValues]


class GoogleTrendsResponseInterestByRegion(TypedDict):
    resolution: str
    """What a row is: countries worldwide, a country's regions, and so on."""
    regions: list[GoogleTrendsResponseInterestByRegionRegions]
    """Regions with data for any keyword, highest first."""


class GoogleTrendsResponseRelatedQueriesTop(TypedDict):
    query: str
    value: int
    """Top: 0 to 100 against the first query. Rising: growth in percent."""
    breakout: bool
    """Rising only: Trends shows "Breakout" for growth over 5,000%. Always false in top."""


class GoogleTrendsResponseRelatedQueriesRising(TypedDict):
    query: str
    value: int
    """Top: 0 to 100 against the first query. Rising: growth in percent."""
    breakout: bool
    """Rising only: Trends shows "Breakout" for growth over 5,000%. Always false in top."""


class GoogleTrendsResponseRelatedQueries(TypedDict):
    keyword: str
    top: list[GoogleTrendsResponseRelatedQueriesTop]
    rising: list[GoogleTrendsResponseRelatedQueriesRising]


class GoogleTrendsResponse(TypedDict):
    engine: Literal['google_trends']
    """Always `google_trends`."""
    family: Literal['search']
    """Always `search`."""
    query: GoogleTrendsResponseQuery
    """The request as served: keywords[] (from q), geo (null for worldwide), date, search_type."""
    interest_over_time: GoogleTrendsResponseInterestOverTime | None
    """timeline[]: { time (period start, ISO 8601 UTC), label (as Trends prints it), partial (period still in progress), values[] }, and averages[] when Trends gives them (comparisons over a fixed range). Each values item is { keyword, value }: value 0 to 100, null where Trends has no data for that keyword. Null when Trends has too little data for the keywords; that call is not charged."""
    interest_by_region: GoogleTrendsResponseInterestByRegion | None
    """resolution (country worldwide, region within a country, metro, city) and regions[]: { geo_code, name, values[] }, highest first, regions without data left out. Each values item is { keyword, value }: value 0 to 100, null where Trends has no data for that keyword."""
    related_queries: list[GoogleTrendsResponseRelatedQueries]
    """One entry per keyword Trends loaded: { keyword, top[], rising[] }, each query { query, value, breakout }. Top values are 0 to 100; rising values are growth in percent, and breakout is true where Trends shows Breakout (over 5,000%). A comparison of four or five keywords has entries for three or four of them."""


class IndeedJobsResponseQuery(TypedDict):
    q: str
    country: str
    location: str | None
    job_type: str | None
    remote: bool
    posted: str | None


class IndeedJobsResponseResultsSalary(TypedDict):
    min: float | None
    max: float | None
    median: float | None
    """Only boards that publish a midpoint fill this."""
    currency: str | None
    """ISO 4217 code, such as USD."""
    period: str | None
    source: str | None


class IndeedJobsResponseResults(TypedDict):
    position: int
    """1-based rank in the results."""
    job_id: str
    title: str
    company: str
    location: str | None
    workplace_type: str | None
    remote: bool
    salary_text: str | None
    """The pay as the card shows it."""
    salary: IndeedJobsResponseResultsSalary | None
    job_type: str | None
    """As Indeed words it, such as Full-time."""
    posted_age: str | None
    """The card's age label."""
    posted_at: str | None
    snippet: str | None
    benefits: list[str]
    company_rating: float | None
    company_reviews_count: int | None
    company_url: str | None
    easy_apply: bool | None
    urgently_hiring: bool
    sponsored: bool
    """Indeed sells placement for this listing. It is still a real opening."""
    url: str
    """Absolute URL."""


class IndeedJobsResponse(TypedDict):
    engine: Literal['indeed']
    """Always "indeed"."""
    family: Literal['jobs']
    """Always "jobs"."""
    query: IndeedJobsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Postings Indeed matched for the search across the whole site, not just the cards returned."""
    unique_results: int | None
    """total_results after Indeed merges duplicate postings. Use it to measure demand."""
    results: list[IndeedJobsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


class IndeedJobResponseQuery(TypedDict):
    job_id: str
    country: str


class IndeedJobResponseJobSalary(TypedDict):
    min: float | None
    max: float | None
    median: float | None
    """Only boards that publish a midpoint fill this."""
    currency: str | None
    """ISO 4217 code, such as USD."""
    period: str | None
    source: str | None


class IndeedJobResponseJobHighlights(TypedDict):
    qualifications: list[str]
    responsibilities: list[str]
    benefits: list[str]


class IndeedJobResponseJob(TypedDict):
    job_id: str
    title: str
    company: str
    location: str | None
    workplace_type: str | None
    remote: bool
    salary_text: str | None
    salary: IndeedJobResponseJobSalary | None
    job_type: str | None
    posted_at: str | None
    valid_through: str | None
    company_logo: str | None
    company_url: str | None
    benefits: list[str]
    direct_apply: bool | None
    url: str
    """Absolute URL."""
    highlights: IndeedJobResponseJobHighlights
    """Bullet points grouped by the heading they sit under in the description."""
    paragraphs: list[str]
    """The description, one paragraph or bullet per entry."""


class IndeedJobResponse(TypedDict):
    engine: Literal['indeed']
    """Always "indeed"."""
    family: Literal['jobs']
    """Always "jobs"."""
    query: IndeedJobResponseQuery
    """The request as resolved, with defaults filled in."""
    job: IndeedJobResponseJob
    """The posting."""


class IndeedCompaniesResponseQuery(TypedDict):
    q: str


class IndeedCompaniesResponseResults(TypedDict):
    position: int
    company: str
    """The company's id: pass it as company."""
    name: str
    rating: float | None
    reviews_count: int
    description: str | None
    logo: str | None
    url: str
    """Absolute URL."""


class IndeedCompaniesResponse(TypedDict):
    engine: Literal['indeed']
    """Always "indeed"."""
    family: Literal['jobs']
    """Always "jobs"."""
    query: IndeedCompaniesResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[IndeedCompaniesResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


class IndeedCompanyResponseQuery(TypedDict):
    company: str


class IndeedCompanyResponseCompanyRatings(TypedDict):
    work_life_balance: float | None
    compensation_benefits: float | None
    job_security_advancement: float | None
    management: float | None
    culture: float | None


class IndeedCompanyResponseCompanyRatingHistory(TypedDict):
    year: int
    rating: float


class IndeedCompanyResponseCompanyWellbeing(TypedDict):
    category: str
    score: float


class IndeedCompanyResponseCompanyCeo(TypedDict):
    name: str
    approval: float | None
    photo: str | None


class IndeedCompanyResponseCompanySalaries(TypedDict):
    category: str | None
    title: str
    salary_text: str
    salary: float | None
    period: str | None
    reports: int | None


class IndeedCompanyResponseCompanyLocations(TypedDict):
    name: str
    rating: float | None


class IndeedCompanyResponseCompanyFaqs(TypedDict):
    question: str
    answer: str


class IndeedCompanyResponseCompanySimilarCompanies(TypedDict):
    company: str
    """The company's id: pass it as company."""
    name: str
    rating: float | None
    reviews_count: int | None
    url: str
    """Absolute URL."""


class IndeedCompanyResponseCompany(TypedDict):
    company: str
    """The company's id: pass it as company."""
    name: str
    url: str
    """Absolute URL."""
    logo: str | None
    rating: float | None
    reviews_count: int | None
    ratings: IndeedCompanyResponseCompanyRatings | None
    rating_history: list[IndeedCompanyResponseCompanyRatingHistory]
    wellbeing_score: float | None
    """Indeed's Work Wellbeing Score, 0 to 100."""
    wellbeing: list[IndeedCompanyResponseCompanyWellbeing]
    """The survey answers behind the wellbeing score."""
    description: str | None
    industry: str | None
    headquarters: str | None
    founded: int | None
    employees: str | None
    revenue: str | None
    website: str | None
    ceo: IndeedCompanyResponseCompanyCeo | None
    jobs_count: int | None
    salaries: list[IndeedCompanyResponseCompanySalaries]
    locations: list[IndeedCompanyResponseCompanyLocations]
    faqs: list[IndeedCompanyResponseCompanyFaqs]
    similar_companies: list[IndeedCompanyResponseCompanySimilarCompanies]


class IndeedCompanyResponse(TypedDict):
    engine: Literal['indeed']
    """Always "indeed"."""
    family: Literal['jobs']
    """Always "jobs"."""
    query: IndeedCompanyResponseQuery
    """The request as resolved, with defaults filled in."""
    company: IndeedCompanyResponseCompany
    """The company's profile."""


class IndeedReviewsResponseQuery(TypedDict):
    company: str
    sort_by: str
    page: int


class IndeedReviewsResponseCompany(TypedDict):
    company: str
    """The company's id: pass it as company."""
    name: str
    rating: float | None
    reviews_count: int | None
    url: str
    """Absolute URL."""


class IndeedReviewsResponseResultsRatings(TypedDict):
    work_life_balance: float | None
    compensation_benefits: float | None
    job_security_advancement: float | None
    management: float | None
    culture: float | None


class IndeedReviewsResponseResults(TypedDict):
    position: int
    review_id: str
    title: str | None
    text: str | None
    pros: str | None
    cons: str | None
    rating: float | None
    ratings: IndeedReviewsResponseResultsRatings
    job_title: str | None
    location: str | None
    country: str | None
    current_employee: bool | None
    date: str | None
    """The day the review was posted, YYYY-MM-DD."""
    helpful_count: int
    unhelpful_count: int
    url: str | None


class IndeedReviewsResponse(TypedDict):
    engine: Literal['indeed']
    """Always "indeed"."""
    family: Literal['jobs']
    """Always "jobs"."""
    query: IndeedReviewsResponseQuery
    """The request as resolved, with defaults filled in."""
    company: IndeedReviewsResponseCompany
    """The company reviewed: company, name, rating, reviews_count, url."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """The company's reviews on Indeed, across every country."""
    results: list[IndeedReviewsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class InstagramPostResponseQuery(TypedDict):
    shortcode: str


class InstagramPostResponsePostMedia(TypedDict):
    type: str
    image: str | None
    video_url: str | None
    width: int | None
    height: int | None
    duration_ms: int | None


class InstagramPostResponsePostAuthor(TypedDict):
    user_id: str
    username: str
    full_name: str | None
    verified: bool
    url: str
    """Absolute URL."""
    private: bool
    avatar: str | None


class InstagramPostResponsePostCoauthors(TypedDict):
    user_id: str
    username: str
    full_name: str | None
    verified: bool
    url: str
    """Absolute URL."""


class InstagramPostResponsePostTaggedUsers(TypedDict):
    user_id: str
    username: str
    full_name: str | None
    verified: bool
    url: str
    """Absolute URL."""


class InstagramPostResponsePostAudio(TypedDict):
    audio_id: str
    title: str | None
    artist: str | None


class InstagramPostResponsePostLatestCommentsAuthor(TypedDict):
    user_id: str
    username: str
    full_name: str | None
    verified: bool
    url: str
    """Absolute URL."""


class InstagramPostResponsePostLatestComments(TypedDict):
    comment_id: str
    text: str
    published_at: str | None
    likes_count: int | None
    author: InstagramPostResponsePostLatestCommentsAuthor


class InstagramPostResponsePost(TypedDict):
    shortcode: str
    post_id: str
    url: str
    """Absolute URL."""
    type: str
    caption: str
    caption_edited: bool | None
    alt_text: str | None
    hashtags: list[str]
    mentions: list[str]
    published_at: str | None
    duration_ms: int | None
    cover: str | None
    media: list[InstagramPostResponsePostMedia]
    """One entry per photo or video; a carousel has one per slide."""
    likes_count: int | None
    """Null when the author hides like counts."""
    comments_count: int | None
    author: InstagramPostResponsePostAuthor
    coauthors: list[InstagramPostResponsePostCoauthors] | None
    tagged_users: list[InstagramPostResponsePostTaggedUsers] | None
    audio: InstagramPostResponsePostAudio | None
    """The post's original sound. A licensed song is not read."""
    latest_comments: list[InstagramPostResponsePostLatestComments] | None


class InstagramPostResponse(TypedDict):
    engine: Literal['instagram']
    """Always "instagram"."""
    family: Literal['social']
    """Always "social"."""
    query: InstagramPostResponseQuery
    """The request as resolved, with defaults filled in."""
    post: InstagramPostResponsePost


class InstagramProfileResponseQuery(TypedDict):
    username: str


class InstagramProfileResponseProfileLinks(TypedDict):
    title: str | None
    url: str
    """Absolute URL."""


class InstagramProfileResponseProfileHighlights(TypedDict):
    highlight_id: str
    title: str | None
    cover: str | None


class InstagramProfileResponseProfileLatestPosts(TypedDict):
    shortcode: str
    url: str
    """Absolute URL."""
    type: str
    caption: str
    alt_text: str | None
    cover: str | None
    author_username: str | None
    """The posting account: another one's on a collaboration."""


class InstagramProfileResponseProfile(TypedDict):
    user_id: str
    username: str
    full_name: str | None
    url: str
    """Absolute URL."""
    bio: str | None
    links: list[InstagramProfileResponseProfileLinks]
    avatar: str | None
    verified: bool
    private: bool
    followers_count: int | None
    following_count: int | None
    posts_count: int | None
    """As Instagram shows it: exact below 10,000, then rounded ("32K")."""
    highlights: list[InstagramProfileResponseProfileHighlights]
    latest_posts: list[InstagramProfileResponseProfileLatestPosts]
    """The first twelve posts on the profile grid, pinned posts first."""


class InstagramProfileResponse(TypedDict):
    engine: Literal['instagram']
    """Always "instagram"."""
    family: Literal['social']
    """Always "social"."""
    query: InstagramProfileResponseQuery
    """The request as resolved, with defaults filled in."""
    profile: InstagramProfileResponseProfile


class InstagramHashtagResponseQuery(TypedDict):
    hashtag: str


class InstagramHashtagResponseHashtag(TypedDict):
    name: str
    url: str
    """Absolute URL."""
    related_searches: list[str]


class InstagramHashtagResponseResultsAuthor(TypedDict):
    user_id: str
    username: str
    verified: bool
    avatar: str | None
    url: str
    """Absolute URL."""


class InstagramHashtagResponseResults(TypedDict):
    position: int
    """Rank on the page, from 1."""
    shortcode: str
    """The code in the reel's link; pass it to Post. post_id is Instagram's numeric id."""
    post_id: str
    url: str
    """The reel's link."""
    type: str
    """reel; photo if Instagram ever lists one."""
    caption: str
    """The caption; hashtags[] lists the tags in it."""
    hashtags: list[str]
    cover: str | None
    """The cover image, 640px."""
    video_url: str | None
    """A link to the video file. It expires."""
    plays_count: int | None
    """Plays. Null when the author hides counts."""
    author: InstagramHashtagResponseResultsAuthor
    """user_id, username, verified, avatar, url."""


class InstagramHashtagResponse(TypedDict):
    engine: Literal['instagram']
    """Always "instagram"."""
    family: Literal['social']
    """Always "social"."""
    query: InstagramHashtagResponseQuery
    """The request as resolved, with defaults filled in."""
    hashtag: InstagramHashtagResponseHashtag
    """name, url, and related_searches[]: the searches Instagram suggests next to the tag, often empty."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Reels under the tag, as Instagram prints the number (4.5M is 4500000). Null when the page prints none."""
    results: list[InstagramHashtagResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


class InstagramPostsResponseQuery(TypedDict):
    username: str
    newer_than: str | None
    """Only items published at or after this time (ISO 8601, UTC) came back; null when unset."""


class InstagramPostsResponseProfileLinks(TypedDict):
    title: str | None
    url: str
    """Absolute URL."""


class InstagramPostsResponseProfile(TypedDict):
    user_id: str
    username: str
    full_name: str | None
    url: str
    """Absolute URL."""
    bio: str | None
    links: list[InstagramPostsResponseProfileLinks]
    avatar: str | None
    verified: bool
    private: bool
    followers_count: int | None
    following_count: int | None
    posts_count: int | None
    """As Instagram shows it: exact below 10,000, then rounded ("32K")."""


class InstagramPostsResponseResultsMedia(TypedDict):
    type: str
    image: str | None
    video_url: str | None
    width: int | None
    height: int | None
    duration_ms: int | None


class InstagramPostsResponseResultsAuthor(TypedDict):
    user_id: str
    username: str
    full_name: str | None
    verified: bool
    url: str
    """Absolute URL."""
    private: bool
    avatar: str | None


class InstagramPostsResponseResultsCoauthors(TypedDict):
    user_id: str
    username: str
    full_name: str | None
    verified: bool
    url: str
    """Absolute URL."""


class InstagramPostsResponseResultsTaggedUsers(TypedDict):
    user_id: str
    username: str
    full_name: str | None
    verified: bool
    url: str
    """Absolute URL."""


class InstagramPostsResponseResultsAudio(TypedDict):
    audio_id: str
    title: str | None
    artist: str | None


class InstagramPostsResponseResultsLatestCommentsAuthor(TypedDict):
    user_id: str
    username: str
    full_name: str | None
    verified: bool
    url: str
    """Absolute URL."""


class InstagramPostsResponseResultsLatestComments(TypedDict):
    comment_id: str
    text: str
    published_at: str | None
    likes_count: int | None
    author: InstagramPostsResponseResultsLatestCommentsAuthor


class InstagramPostsResponseResults(TypedDict):
    position: int
    """Place on the grid, from 1; pinned posts come first."""
    shortcode: str
    """The code in the post's link; post_id is Instagram's numeric id."""
    post_id: str
    url: str
    """Absolute URL."""
    type: str
    """photo, video, reel, or carousel."""
    caption: str
    """The caption; hashtags[] and mentions[] list what is in it."""
    caption_edited: bool | None
    alt_text: str | None
    hashtags: list[str]
    mentions: list[str]
    published_at: str | None
    """When it was posted, ISO 8601 UTC."""
    duration_ms: int | None
    cover: str | None
    media: list[InstagramPostsResponseResultsMedia]
    """Each photo or video: type, image, video_url, width, height, duration_ms. The links expire after a few days."""
    likes_count: int | None
    """Likes, exact; null when the author hides them. comments_count is the comment total."""
    comments_count: int | None
    author: InstagramPostsResponseResultsAuthor
    coauthors: list[InstagramPostsResponseResultsCoauthors] | None
    tagged_users: list[InstagramPostsResponseResultsTaggedUsers] | None
    audio: InstagramPostsResponseResultsAudio | None
    """The post's original sound. A licensed song is not read."""
    latest_comments: list[InstagramPostsResponseResultsLatestComments] | None
    """The newest comments the post's page shows, usually 12 to 15: comment_id, text, published_at, likes_count, author. Null when not known."""


class InstagramPostsResponse(TypedDict):
    engine: Literal['instagram']
    """Always "instagram"."""
    family: Literal['social']
    """Always "social"."""
    query: InstagramPostsResponseQuery
    """The request as resolved, with defaults filled in."""
    profile: InstagramPostsResponseProfile
    """The account, as Profiles returns it, without highlights and grid posts."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Posts on the account, as Instagram shows the number: exact below 10,000, rounded above (32K is 32000)."""
    results: list[InstagramPostsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


class InstagramReelsResponseQuery(TypedDict):
    username: str
    newer_than: str | None
    """Only reels created at or after this time (ISO 8601, UTC) came back; null when unset."""


class InstagramReelsResponseResults(TypedDict):
    position: int
    """Place on the reels tab, from 1; pinned reels come first."""
    shortcode: str
    """The code in the reel's link; pass it to Post. post_id is Instagram's numeric id."""
    post_id: str
    url: str
    """The reel's link."""
    created_at: str | None
    """When the reel was uploaded, read from its id, ISO 8601 UTC. Usually the minute it went out; a scheduled reel goes out later. Post returns when it went out."""
    cover: str | None
    """The cover image, 640px."""
    pinned: bool
    """Pinned to the top of the reels tab."""
    plays_count: int | None
    """Plays; null when the author hides counts. likes_count is likes, null likewise."""
    likes_count: int | None
    """Null when the author hides counts."""
    comments_count: int | None
    """Comments."""


class InstagramReelsResponse(TypedDict):
    engine: Literal['instagram']
    """Always "instagram"."""
    family: Literal['social']
    """Always "social"."""
    query: InstagramReelsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the reels tab shows no count."""
    results: list[InstagramReelsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


class InstagramCommentsResponseQuery(TypedDict):
    shortcode: str


class InstagramCommentsResponseResultsAuthor(TypedDict):
    user_id: str | None
    username: str
    full_name: str | None
    verified: bool | None
    avatar: str | None
    url: str
    """Absolute URL."""


class InstagramCommentsResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    comment_id: str
    """Instagram's id for the comment."""
    text: str
    """The comment."""
    published_at: str | None
    """ISO 8601 UTC."""
    likes_count: int | None
    """Likes."""
    replies_count: int | None
    """Replies to it; null when Instagram does not show it. Their text is not read."""
    author: InstagramCommentsResponseResultsAuthor
    """user_id, username, full_name, verified, avatar, url."""


class InstagramCommentsResponse(TypedDict):
    engine: Literal['instagram']
    """Always "instagram"."""
    family: Literal['social']
    """Always "social"."""
    query: InstagramCommentsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[InstagramCommentsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class InstagramTaggedResponseQuery(TypedDict):
    username: str


class InstagramTaggedResponseResultsLocation(TypedDict):
    name: str
    lat: float | None
    lng: float | None


class InstagramTaggedResponseResultsAuthor(TypedDict):
    user_id: str | None
    username: str
    full_name: str | None
    verified: bool | None
    avatar: str | None
    url: str
    """Absolute URL."""


class InstagramTaggedResponseResultsTaggedUsers(TypedDict):
    user_id: str | None
    username: str
    full_name: str | None


class InstagramTaggedResponseResultsAudio(TypedDict):
    audio_id: str
    title: str | None
    artist: str | None


class InstagramTaggedResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    shortcode: str
    """The post or reel's shortcode; send it to Posts or Comments."""
    post_id: str
    """Instagram's numeric id."""
    url: str
    """The post or reel's page."""
    type: str
    """`photo`, `video`, `reel`, or `carousel`."""
    caption: str
    """The caption."""
    hashtags: list[str]
    """Hashtags in the caption, without #."""
    mentions: list[str]
    """Accounts mentioned, without @."""
    published_at: str | None
    """ISO 8601 UTC."""
    duration_ms: int | None
    """A video's length."""
    cover: str | None
    """The cover image; null where the listing has none."""
    video_url: str | None
    """The video file."""
    plays_count: int | None
    """Plays; null when the author hides counts."""
    likes_count: int | None
    """Likes; null when the author hides counts."""
    comments_count: int | None
    """Comments."""
    shares_count: int | None
    """Shares."""
    paid_partnership: bool | None
    """Marked as a paid partnership."""
    location: InstagramTaggedResponseResultsLocation | None
    """name, lat, lng."""
    author: InstagramTaggedResponseResultsAuthor
    """user_id, username, full_name, verified, avatar, url."""
    tagged_users: list[InstagramTaggedResponseResultsTaggedUsers] | None
    """Accounts tagged in it: user_id, username, full_name."""
    audio: InstagramTaggedResponseResultsAudio | None
    """audio_id, title, artist."""


class InstagramTaggedResponse(TypedDict):
    engine: Literal['instagram']
    """Always "instagram"."""
    family: Literal['social']
    """Always "social"."""
    query: InstagramTaggedResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[InstagramTaggedResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class InstagramSearchResponseQuery(TypedDict):
    q: str


class InstagramSearchResponseResultsLocation(TypedDict):
    name: str
    lat: float | None
    lng: float | None


class InstagramSearchResponseResultsAuthor(TypedDict):
    user_id: str | None
    username: str
    full_name: str | None
    verified: bool | None
    avatar: str | None
    url: str
    """Absolute URL."""


class InstagramSearchResponseResultsTaggedUsers(TypedDict):
    user_id: str | None
    username: str
    full_name: str | None


class InstagramSearchResponseResultsAudio(TypedDict):
    audio_id: str
    title: str | None
    artist: str | None


class InstagramSearchResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    shortcode: str
    """The post or reel's shortcode; send it to Posts or Comments."""
    post_id: str
    """Instagram's numeric id."""
    url: str
    """The post or reel's page."""
    type: str
    """`photo`, `video`, `reel`, or `carousel`."""
    caption: str
    """The caption."""
    hashtags: list[str]
    """Hashtags in the caption, without #."""
    mentions: list[str]
    """Accounts mentioned, without @."""
    published_at: str | None
    """ISO 8601 UTC."""
    duration_ms: int | None
    """A video's length."""
    cover: str | None
    """The cover image; null where the listing has none."""
    video_url: str | None
    """The video file."""
    plays_count: int | None
    """Plays; null when the author hides counts."""
    likes_count: int | None
    """Likes; null when the author hides counts."""
    comments_count: int | None
    """Comments."""
    shares_count: int | None
    """Shares; null where the search does not say."""
    paid_partnership: bool | None
    """Marked as a paid partnership; null where the search does not say."""
    location: InstagramSearchResponseResultsLocation | None
    """name, lat, lng."""
    author: InstagramSearchResponseResultsAuthor
    """user_id, username, full_name, verified, avatar, url."""
    tagged_users: list[InstagramSearchResponseResultsTaggedUsers] | None
    """Accounts tagged in it: user_id, username, full_name."""
    audio: InstagramSearchResponseResultsAudio | None
    """audio_id, title, artist."""


class InstagramSearchResponse(TypedDict):
    engine: Literal['instagram']
    """Always "instagram"."""
    family: Literal['social']
    """Always "social"."""
    query: InstagramSearchResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[InstagramSearchResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class InstagramContactResponseQuery(TypedDict):
    username: str


class InstagramContactResponseContactLinks(TypedDict):
    url: str
    """Absolute URL."""
    title: str | None


class InstagramContactResponseContact(TypedDict):
    username: str
    full_name: str | None
    url: str
    """Absolute URL."""
    emails: list[str]
    """Emails on the account: its contact button first, then any in its bio."""
    phones: list[str]
    """Phone numbers on the account, as it shows them."""
    website: str | None
    links: list[InstagramContactResponseContactLinks]
    """The links in its bio."""
    biography: str | None
    business_account: bool | None
    verified: bool | None
    private: bool | None


class InstagramContactResponse(TypedDict):
    engine: Literal['instagram']
    """Always "instagram"."""
    family: Literal['social']
    """Always "social"."""
    query: InstagramContactResponseQuery
    """The request as resolved, with defaults filled in."""
    contact: InstagramContactResponseContact | None
    """Null when the account shows no email or phone; the request is then free."""


class LinkedinProfileResponseQuery(TypedDict):
    profile: str


class LinkedinProfileResponseProfileExperience(TypedDict):
    title: str
    company: str | None
    company_id: str | None
    company_url: str | None
    employment_type: str | None
    workplace_type: str | None
    location: str | None
    start_date: str | None
    """As LinkedIn shows it: "Feb 2014" or "2000"."""
    end_date: str | None
    """As LinkedIn shows it; null while current."""
    current: bool
    duration: str | None
    """As LinkedIn shows it: "3 yrs 2 mos"."""
    description: str | None


class LinkedinProfileResponseProfileEducation(TypedDict):
    school: str
    school_id: str | None
    school_url: str | None
    degree: str | None
    field_of_study: str | None
    start_date: str | None
    end_date: str | None


class LinkedinProfileResponseProfileCertifications(TypedDict):
    title: str
    issuer: str | None
    issued: str | None


class LinkedinProfileResponseProfile(TypedDict):
    profile_id: str | None
    """LinkedIn's member id; stable when the public id changes."""
    public_id: str
    """The name in the profile's URL: williamhgates."""
    url: str
    """Absolute URL."""
    first_name: str | None
    last_name: str | None
    full_name: str
    headline: str | None
    about: str | None
    location: str | None
    city: str | None
    state: str | None
    country: str | None
    country_code: str | None
    """ISO 3166-1 alpha-2."""
    photo: str | None
    cover_image: str | None
    followers_count: int | None
    connections_count: int | None
    """As LinkedIn counts them; it shows 500 for any number above."""
    verified: bool | None
    premium: bool | None
    influencer: bool | None
    creator: bool | None
    open_to_work: bool | None
    hiring: bool | None
    experience: list[LinkedinProfileResponseProfileExperience]
    education: list[LinkedinProfileResponseProfileEducation]
    skills: list[str]
    certifications: list[LinkedinProfileResponseProfileCertifications]
    languages: list[str]


class LinkedinProfileResponse(TypedDict):
    engine: Literal['linkedin']
    """Always "linkedin"."""
    family: Literal['social']
    """Always "social"."""
    query: LinkedinProfileResponseQuery
    """The request as resolved, with defaults filled in."""
    profile: LinkedinProfileResponseProfile


class LinkedinCompanyResponseQuery(TypedDict):
    company: str


class LinkedinCompanyResponseCompanyEmployeesRange(TypedDict):
    min: int | None
    max: int | None


class LinkedinCompanyResponseCompanyLocations(TypedDict):
    line1: str | None
    city: str | None
    postal_code: str | None
    country: str | None
    headquarters: bool


class LinkedinCompanyResponseCompanyFunding(TypedDict):
    rounds: int | None
    last_round_type: str | None
    crunchbase_url: str | None


class LinkedinCompanyResponseCompany(TypedDict):
    company_id: str | None
    slug: str | None
    """The name in the page's URL: microsoft."""
    url: str
    """Absolute URL."""
    name: str
    tagline: str | None
    description: str | None
    website: str | None
    industry: str | None
    company_type: str | None
    """"Public Company", "Privately Held", and the like."""
    employees_count: int | None
    """Members who list it as their employer."""
    employees_range: LinkedinCompanyResponseCompanyEmployeesRange | None
    """The size band the company states; max is null for the top band."""
    followers_count: int | None
    founded_year: int | None
    specialities: list[str]
    locations: list[LinkedinCompanyResponseCompanyLocations]
    logo: str | None
    verified: bool | None
    funding: LinkedinCompanyResponseCompanyFunding | None
    """From Crunchbase, as the page shows it; null when it shows none."""


class LinkedinCompanyResponse(TypedDict):
    engine: Literal['linkedin']
    """Always "linkedin"."""
    family: Literal['social']
    """Always "social"."""
    query: LinkedinCompanyResponseQuery
    """The request as resolved, with defaults filled in."""
    company: LinkedinCompanyResponseCompany


class LinkedinJobResponseQuery(TypedDict):
    job_id: str


class LinkedinJobResponseJobCompany(TypedDict):
    company_id: str | None
    slug: str | None
    name: str | None
    url: str | None
    logo: str | None
    website: str | None
    employees_count: int | None
    followers_count: int | None


class LinkedinJobResponseJobSalary(TypedDict):
    min: float | None
    max: float | None
    text: str | None


class LinkedinJobResponseJobHiringTeam(TypedDict):
    name: str
    title: str | None
    url: str | None


class LinkedinJobResponseJob(TypedDict):
    job_id: str
    url: str
    """Absolute URL."""
    title: str
    description: str | None
    company: LinkedinJobResponseJobCompany | None
    location: str | None
    city: str | None
    state: str | None
    country: str | None
    country_code: str | None
    remote: bool | None
    workplace_type: str | None
    employment_type: str | None
    """"full_time", "part_time", "contract", and the like."""
    experience_level: str | None
    industries: list[str]
    salary: LinkedinJobResponseJobSalary | None
    applicants_count: int | None
    views_count: int | None
    posted_at: str | None
    """ISO 8601, UTC."""
    expires_at: str | None
    """ISO 8601, UTC."""
    status: str | None
    """"listed" while it takes applications, "closed" after."""
    apply_url: str | None
    """The employer's own application page, when it has one."""
    easy_apply: bool | None
    applicant_tracking_system: str | None
    """"Workday", "Greenhouse", and the like."""
    benefits: list[str]
    hiring_team: list[LinkedinJobResponseJobHiringTeam]


class LinkedinJobResponse(TypedDict):
    engine: Literal['linkedin']
    """Always "linkedin"."""
    family: Literal['jobs']
    """Always "jobs"."""
    query: LinkedinJobResponseQuery
    """The request as resolved, with defaults filled in."""
    job: LinkedinJobResponseJob


class LinkedinJobsResponseQuery(TypedDict):
    q: str
    location: str | None
    posted: str | None
    employment_type: str | None
    experience_level: str | None
    workplace: str | None
    company_id: str | None


class LinkedinJobsResponseResults(TypedDict):
    position: int
    """Rank across pages, from 1."""
    job_id: str
    """LinkedIn's job id; send it to Job Details as `job_id`."""
    url: str
    """The posting on LinkedIn."""
    title: str
    """The job title."""
    company: str | None
    """The hiring company's name."""
    company_url: str | None
    """The company's LinkedIn page."""
    logo: str | None
    """The company's logo."""
    location: str | None
    """Where the job is, as LinkedIn shows it."""
    posted_at: str | None
    """When it was posted, ISO 8601 UTC."""


class LinkedinJobsResponse(TypedDict):
    engine: Literal['linkedin']
    """Always "linkedin"."""
    family: Literal['jobs']
    """Always "jobs"."""
    query: LinkedinJobsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[LinkedinJobsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class LinkedinPostsResponseQuery(TypedDict):
    q: str
    posted: str | None


class LinkedinPostsResponseResultsAuthor(TypedDict):
    name: str | None
    url: str | None
    """The author's profile or company page."""
    image: str | None


class LinkedinPostsResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    post_id: str
    """The post's activity id."""
    url: str
    """The post's page."""
    text: str | None
    """The text."""
    published_at: str | None
    """ISO 8601 UTC."""
    author: LinkedinPostsResponseResultsAuthor
    """name, url, image."""
    reactions_count: int | None
    """Reactions; null where the listing does not show them."""
    comments_count: int | None
    """Comments; null where the listing does not show them."""


class LinkedinPostsResponse(TypedDict):
    engine: Literal['linkedin']
    """Always "linkedin"."""
    family: Literal['social']
    """Always "social"."""
    query: LinkedinPostsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[LinkedinPostsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class LinkedinCompanyPostsResponseQuery(TypedDict):
    company: str


class LinkedinCompanyPostsResponseResultsAuthor(TypedDict):
    name: str | None
    url: str | None
    """The author's profile or company page."""
    image: str | None


class LinkedinCompanyPostsResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    post_id: str
    """The post's activity id."""
    url: str
    """The post's page."""
    text: str | None
    """The text."""
    published_at: str | None
    """ISO 8601 UTC."""
    author: LinkedinCompanyPostsResponseResultsAuthor
    """name, url, image: the post's own author, also on a repost."""
    reactions_count: int | None
    """Reactions; null on pages after the first."""
    comments_count: int | None
    """Comments; null on pages after the first."""


class LinkedinCompanyPostsResponse(TypedDict):
    engine: Literal['linkedin']
    """Always "linkedin"."""
    family: Literal['social']
    """Always "social"."""
    query: LinkedinCompanyPostsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[LinkedinCompanyPostsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class MapResponseQuery(TypedDict):
    url: str
    search: str | None
    max_urls: int
    include_subdomains: bool


class MapResponseSourcesChecked(TypedDict):
    robots_txt: bool
    sitemaps: int
    llms_txt: bool
    html: bool


class MapResponseResults(TypedDict):
    url: str
    """Normalized absolute URL with fragments stripped."""
    source: str
    """Where the URL was first found: `sitemap`, `llms_txt`, or `html`."""
    lastmod: str | None
    """Last-modified date from the XML sitemap, or null."""


class MapResponse(TypedDict):
    engine: Literal['map']
    """Always "map"."""
    family: Literal['web']
    """Always "web"."""
    query: MapResponseQuery
    """The request as resolved, with defaults filled in."""
    sources_checked: MapResponseSourcesChecked
    """Which discovery sources answered: `robots_txt`, `sitemaps` (count read), `llms_txt`, and `html`."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Total discovered URLs matching `search`, before `max_urls` slicing."""
    results: list[MapResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


FacebookAdsResponseQuery = TypedDict('FacebookAdsResponseQuery', {'query': 'str | None', 'page_id': 'str | None', 'country': 'str', 'active_status': 'str', 'media_type': 'str', 'ad_type': 'str', 'exact_phrase': 'bool', 'from': 'str | None', 'to': 'str | None'})


class FacebookAdsResponseResultsPage(TypedDict):
    page_id: str
    name: str | None
    url: str | None
    avatar: str | None
    likes_count: int | None
    categories: list[str]


class FacebookAdsResponseResultsVideos(TypedDict):
    video_url: str
    """Absolute URL."""
    preview_image: str | None


class FacebookAdsResponseResultsCards(TypedDict):
    title: str | None
    body: str | None
    link_url: str | None
    cta_text: str | None
    image: str | None
    video_url: str | None


class FacebookAdsResponseResultsSpend(TypedDict):
    text: str
    """As the Library prints it."""
    lower: float | None
    upper: float | None
    """Null when the Library says only more than the lower bound."""
    currency: str | None
    """ISO 4217, the advertiser's own currency."""


class FacebookAdsResponseResultsImpressions(TypedDict):
    text: str
    """As the Library prints it."""
    lower: float | None
    upper: float | None
    """Null when the Library says only more than the lower bound."""


class FacebookAdsResponseResultsReach(TypedDict):
    text: str
    """As the Library prints it."""
    lower: float | None
    upper: float | None
    """Null when the Library says only more than the lower bound."""


class FacebookAdsResponseResults(TypedDict):
    position: int
    """Place in the Library's results, from 1, counting on across pages."""
    ad_archive_id: str
    """The ad's Library id; url opens it in the Library."""
    url: str
    """The ad in the Ad Library."""
    active: bool
    """Running now. started_at and ended_at are its run dates, ISO 8601 UTC; ended_at is null while it runs."""
    started_at: str | None
    ended_at: str | None
    """Null while it runs."""
    platforms: list[str]
    """Where it runs: facebook, instagram, messenger, threads, audience_network."""
    format: str | None
    """image, video, carousel, dco (several versions), or dpa (a catalog ad)."""
    versions_count: int | None
    """Ads in the Library that share this creative."""
    page: FacebookAdsResponseResultsPage
    """The advertiser: page_id, name, url, avatar, likes_count, categories."""
    title: str | None
    body: str | None
    """The ad's text. title, caption (the domain shown), link_url, and link_description go with it."""
    caption: str | None
    """The domain shown under the creative."""
    link_url: str | None
    link_description: str | None
    cta_text: str | None
    """The button, such as "Shop now"; cta_type is its kind."""
    cta_type: str | None
    images: list[str]
    """The creative's images, full size."""
    videos: list[FacebookAdsResponseResultsVideos]
    """The creative's videos: video_url, preview_image."""
    cards: list[FacebookAdsResponseResultsCards]
    """A carousel's cards, or a catalog ad's products: title, body, link_url, cta_text, image, video_url."""
    categories: list[str]
    """Special categories the Library files it under, such as "POLITICAL"."""
    paid_for_by: str | None
    """A political or issue ad's disclaimer: who paid for it."""
    spend: FacebookAdsResponseResultsSpend | None
    """Amount spent: text as the Library prints it ("$500K - $600K"), lower, upper (null for "more than"), and currency, the advertiser's own. Political and issue ads only."""
    impressions: FacebookAdsResponseResultsImpressions | None
    """Times shown, as a range: text, lower, upper. Political and issue ads only."""
    reach: FacebookAdsResponseResultsReach | None
    """People reached, the Library's estimate: text, lower, upper. Political and issue ads only."""


class FacebookAdsResponse(TypedDict):
    engine: Literal['facebook']
    """Always "facebook"."""
    family: Literal['social']
    """Always "social"."""
    query: FacebookAdsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Ads matching, as the Library counts them; it stops at 50,000, so 50001 means more."""
    results: list[FacebookAdsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class RedditSearchResponseQuery(TypedDict):
    q: str
    subreddit: str | None
    """The subreddit searched; null for all of Reddit."""
    sort: str | None
    time: str | None


class RedditSearchResponseResultsMedia(TypedDict):
    type: str
    """"image", "video", "gallery", and the like."""
    url: str
    """Absolute URL."""
    video_url: str | None
    width: int | None
    height: int | None


class RedditSearchResponseResults(TypedDict):
    position: int
    """Rank across pages, from 1."""
    post_id: str
    """Reddit's post id, such as `1w58kht`; send it to Posts or Comments as `post`."""
    url: str
    """The post's page on Reddit."""
    title: str
    """The title."""
    author: str | None
    """The poster's username; null for a deleted account."""
    author_id: str | None
    subreddit: str
    """The subreddit, without r/."""
    published_at: str | None
    """ISO 8601 UTC."""
    edited_at: str | None
    """When it was last edited, ISO 8601 UTC; null when not edited, or when Reddit does not say."""
    score: int | None
    """Upvotes minus downvotes, as Reddit shows it."""
    upvote_ratio: float | None
    """The share of votes that are upvotes, 0 to 1."""
    comments_count: int | None
    """Comments."""
    body: str | None
    """A text post's text, as Markdown; null for a link post, and where a listing shows none."""
    link_url: str | None
    """Where a link post points; null for a text post."""
    domain: str | None
    """The link's site, or `self.<subreddit>` for a text post."""
    image: str | None
    """The post's preview image."""
    media: list[RedditSearchResponseResultsMedia] | None
    """Images and videos: type, url, video_url, width, height. Null when the listing does not say."""
    nsfw: bool | None
    """Marked NSFW."""
    locked: bool | None
    """Locked: no new comments."""
    archived: bool | None
    """Archived: no new votes or comments."""


class RedditSearchResponse(TypedDict):
    engine: Literal['reddit']
    """Always "reddit"."""
    family: Literal['social']
    """Always "social"."""
    query: RedditSearchResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[RedditSearchResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class RedditSubredditResponseQuery(TypedDict):
    subreddit: str
    sort: str
    time: str | None


class RedditSubredditResponseResultsMedia(TypedDict):
    type: str
    """"image", "video", "gallery", and the like."""
    url: str
    """Absolute URL."""
    video_url: str | None
    width: int | None
    height: int | None


class RedditSubredditResponseResults(TypedDict):
    position: int
    """Rank across pages, from 1."""
    post_id: str
    """Reddit's post id, such as `1w58kht`; send it to Posts or Comments as `post`."""
    url: str
    """The post's page on Reddit."""
    title: str
    """The title."""
    author: str | None
    """The poster's username; null for a deleted account."""
    author_id: str | None
    subreddit: str
    """The subreddit, without r/."""
    published_at: str | None
    """ISO 8601 UTC."""
    edited_at: str | None
    """When it was last edited, ISO 8601 UTC; null when not edited, or when Reddit does not say."""
    score: int | None
    """Upvotes minus downvotes, as Reddit shows it."""
    upvote_ratio: float | None
    """The share of votes that are upvotes, 0 to 1."""
    comments_count: int | None
    """Comments."""
    body: str | None
    """A text post's text, as Markdown; null for a link post, and where a listing shows none."""
    link_url: str | None
    """Where a link post points; null for a text post."""
    domain: str | None
    """The link's site, or `self.<subreddit>` for a text post."""
    image: str | None
    """The post's preview image."""
    media: list[RedditSubredditResponseResultsMedia] | None
    """Images and videos: type, url, video_url, width, height. Null when the listing does not say."""
    nsfw: bool | None
    """Marked NSFW."""
    locked: bool | None
    """Locked: no new comments."""
    archived: bool | None
    """Archived: no new votes or comments."""


class RedditSubredditResponse(TypedDict):
    engine: Literal['reddit']
    """Always "reddit"."""
    family: Literal['social']
    """Always "social"."""
    query: RedditSubredditResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[RedditSubredditResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class RedditPostResponseQuery(TypedDict):
    post_id: str


class RedditPostResponsePostMedia(TypedDict):
    type: str
    """"image", "video", "gallery", and the like."""
    url: str
    """Absolute URL."""
    video_url: str | None
    width: int | None
    height: int | None


class RedditPostResponsePost(TypedDict):
    post_id: str
    """Reddit's base-36 post id: 1w58kht."""
    url: str
    """The post's page on Reddit."""
    title: str
    author: str | None
    """null for a deleted account ("[deleted]" on Reddit)."""
    author_id: str | None
    subreddit: str
    published_at: str | None
    """ISO 8601, UTC."""
    edited_at: str | None
    """null when not edited, or when Reddit does not say."""
    score: int | None
    upvote_ratio: float | None
    comments_count: int | None
    body: str | None
    """The text of a text post, as Markdown; null for a link post, and where a listing shows none."""
    link_url: str | None
    """Where a link post points; null for a text post."""
    domain: str | None
    image: str | None
    media: list[RedditPostResponsePostMedia] | None
    """Images and videos; null when the listing does not say."""
    nsfw: bool | None
    locked: bool | None
    archived: bool | None


class RedditPostResponse(TypedDict):
    engine: Literal['reddit']
    """Always "reddit"."""
    family: Literal['social']
    """Always "social"."""
    query: RedditPostResponseQuery
    """The request as resolved, with defaults filled in."""
    post: RedditPostResponsePost


class RedditCommentsResponseQuery(TypedDict):
    post_id: str


class RedditCommentsResponseResults(TypedDict):
    position: int
    """Order in the thread across pages, from 1."""
    comment_id: str
    """Reddit's comment id."""
    url: str | None
    """The comment's own link."""
    author: str | None
    """The commenter's username; null for a deleted account."""
    body: str
    """The comment, as Markdown."""
    score: int | None
    """Upvotes minus downvotes."""
    published_at: str | None
    """ISO 8601 UTC."""
    parent_id: str | None
    """The comment this one replies to; null for a reply to the post."""


class RedditCommentsResponse(TypedDict):
    engine: Literal['reddit']
    """Always "reddit"."""
    family: Literal['social']
    """Always "social"."""
    query: RedditCommentsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[RedditCommentsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class ReutersSearchResponseQuery(TypedDict):
    section: str | None
    author: str | None


class ReutersSearchResponseListing(TypedDict):
    title: str | None
    url: str
    """Absolute URL."""


class ReutersSearchResponseResultsAuthors(TypedDict):
    name: str
    url: str | None


class ReutersSearchResponseResultsImage(TypedDict):
    url: str
    """Absolute URL."""
    caption: str | None
    credit: str | None


class ReutersSearchResponseResults(TypedDict):
    position: int
    """1-based rank across pages (page 2 of a 10-per-page search starts at 11)."""
    article_id: str | None
    """The publisher's id for the article, when the listing has one."""
    title: str
    """Headline from the listing page."""
    url: str
    """Canonical article URL. Pass it to the same API's /article endpoint."""
    summary: str | None
    """Standfirst or teaser on the card."""
    published_at: str | None
    """ISO-8601 publish time."""
    updated_at: str | None
    """ISO-8601 time of the last update."""
    section: str | None
    """Section label on the card."""
    kicker: str | None
    """Kicker or subsection on the card."""
    authors: list[ReutersSearchResponseResultsAuthors]
    """name and url. Empty when the listing has no byline."""
    image: ReutersSearchResponseResultsImage | None
    """url, caption, credit."""
    content_type: str
    """Usually article."""
    premium: bool | None
    """Null when the listing does not say."""


class ReutersSearchResponse(TypedDict):
    engine: Literal['reuters']
    """Always "reuters"."""
    query: ReutersSearchResponseQuery
    """The request as resolved, with defaults filled in."""
    listing: ReutersSearchResponseListing
    """title and url of the page that was read."""
    family: Literal['news']
    """Always "news"."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Stories on an author page. Null on a section."""
    results: list[ReutersSearchResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Always null: the source shows one page."""


class ReutersArticleResponseQuery(TypedDict):
    url: str
    """Absolute URL."""


class ReutersArticleResponseArticleAuthors(TypedDict):
    name: str
    url: str | None


class ReutersArticleResponseArticleImage(TypedDict):
    url: str
    """Absolute URL."""
    caption: str | None
    credit: str | None


class ReutersArticleResponseArticleRelated(TypedDict):
    title: str
    url: str
    """Absolute URL."""


class ReutersArticleResponseArticle(TypedDict):
    article_id: str | None
    title: str
    description: str | None
    url: str
    """Absolute URL."""
    language: str | None
    authors: list[ReutersArticleResponseArticleAuthors]
    published_at: str | None
    updated_at: str | None
    section: str | None
    subsection: str | None
    tags: list[str]
    image: ReutersArticleResponseArticleImage | None
    highlights: list[str]
    paragraphs: list[str]
    words_count: int
    reading_time_minutes: int
    access: str
    """free: no wall. metered: a free-article meter or registration wall. premium: subscribers only."""
    body_truncated: bool
    """True when the page carried only part of the story (paywall or meter)."""
    related: list[ReutersArticleResponseArticleRelated]


class ReutersArticleResponse(TypedDict):
    engine: Literal['reuters']
    """Always "reuters"."""
    family: Literal['news']
    """Always "news"."""
    query: ReutersArticleResponseQuery
    """The request as resolved, with defaults filled in."""
    article: ReutersArticleResponseArticle
    """The story."""


class ScrapeResponseQueryActionsClick(TypedDict):
    type: Literal['click']
    selector: str


class ScrapeResponseQueryActionsFill(TypedDict):
    type: Literal['fill']
    selector: str
    value: str


class ScrapeResponseQueryActionsSelect(TypedDict):
    type: Literal['select']
    selector: str
    value: str


class ScrapeResponseQueryActionsPress(TypedDict):
    type: Literal['press']
    key: str


class ScrapeResponseQueryActionsScroll(TypedDict):
    type: Literal['scroll']
    to: NotRequired[str]
    selector: NotRequired[str]


class ScrapeResponseQueryActionsWait(TypedDict):
    type: Literal['wait']
    ms: int


class ScrapeResponseQueryActionsWaitFor(TypedDict):
    type: Literal['wait_for']
    selector: str


class ScrapeResponseQuery(TypedDict):
    url: str
    render: bool
    format: str
    include_links: NotRequired[bool]
    max_chars: NotRequired[int]
    country: NotRequired[str]
    session: NotRequired[str]
    wait_for: NotRequired[str]
    wait_ms: NotRequired[int]
    actions: NotRequired[list[ScrapeResponseQueryActionsClick | ScrapeResponseQueryActionsFill | ScrapeResponseQueryActionsSelect | ScrapeResponseQueryActionsPress | ScrapeResponseQueryActionsScroll | ScrapeResponseQueryActionsWait | ScrapeResponseQueryActionsWaitFor]]


class ScrapeResponsePageMetadata(TypedDict):
    description: str | None
    canonical_url: str | None
    og_image: str | None
    author: str | None
    published_at: str | None
    language: str | None


class ScrapeResponsePageLinks(TypedDict):
    text: str
    url: str


class ScrapeResponsePage(TypedDict):
    final_url: str
    """Where the page ended up, after redirects."""
    status: int
    """The HTTP status the site answered with."""
    rendered: bool | None
    """A browser served the page, so its JavaScript ran. Not what was asked. Null when not known."""
    title: str | None
    metadata: NotRequired[ScrapeResponsePageMetadata]
    """Structured metadata extracted from the page head (description, canonical URL, Open Graph image, author, publish date, language)."""
    html: NotRequired[str]
    """The page's HTML, when format=html."""
    markdown: NotRequired[str]
    """The page's main content as markdown, when format=markdown."""
    text: NotRequired[str]
    """The page's main content as plain text, when format=text."""
    truncated: NotRequired[bool]
    """true when content was shortened to fit max_chars."""
    links: NotRequired[list[ScrapeResponsePageLinks]]
    """Deduplicated absolute links on the page, when include_links=true."""


class ScrapeResponse(TypedDict):
    engine: Literal['scrape']
    """Always "scrape"."""
    family: Literal['web']
    """Always "web"."""
    query: ScrapeResponseQuery
    """The request as resolved, with defaults filled in."""
    page: ScrapeResponsePage


class ScreenshotResponseQuery(TypedDict):
    url: str
    format: str
    width: int
    height: int
    full_page: bool
    dark_mode: bool
    delay_ms: int


class ScreenshotResponseCapture(TypedDict):
    final_url: str
    status: int
    title: str | None
    format: str
    content_type: str
    width: int
    height: int
    bytes: int
    data_base64: str


class ScreenshotResponse(TypedDict):
    engine: Literal['screenshot']
    """Always "screenshot"."""
    family: Literal['web']
    """Always "web"."""
    query: ScreenshotResponseQuery
    """The request as resolved, with defaults filled in."""
    capture: ScreenshotResponseCapture


class TiktokVideoResponseQuery(TypedDict):
    video_id: str


class TiktokVideoResponseVideoAuthor(TypedDict):
    user_id: str
    username: str
    nickname: str | None
    verified: bool | None
    avatar: str | None
    url: str
    """Absolute URL."""
    followers_count: int | None
    likes_count: int | None
    videos_count: int | None


class TiktokVideoResponseVideoMusic(TypedDict):
    music_id: str
    title: str | None
    author: str | None
    original: bool | None
    duration_ms: int | None


class TiktokVideoResponseVideo(TypedDict):
    video_id: str
    url: str
    """Absolute URL."""
    type: str | None
    """A photo post is a slideshow of images with a soundtrack. Null when not known."""
    description: str
    published_at: str | None
    """ISO 8601, UTC."""
    duration_ms: int | None
    cover: str | None
    images: list[str] | None
    """A photo post's slides; null when not known."""
    hashtags: list[str]
    mentions: list[str]
    language: str | None
    country: str | None
    is_ad: bool | None
    ai_generated: bool | None
    views_count: int | None
    likes_count: int | None
    comments_count: int | None
    shares_count: int | None
    saves_count: int | None
    reposts_count: int | None
    author: TiktokVideoResponseVideoAuthor
    music: TiktokVideoResponseVideoMusic | None


class TiktokVideoResponse(TypedDict):
    engine: Literal['tiktok']
    """Always "tiktok"."""
    family: Literal['video']
    """Always "video"."""
    query: TiktokVideoResponseQuery
    """The request as resolved, with defaults filled in."""
    video: TiktokVideoResponseVideo


class TiktokProfileResponseQuery(TypedDict):
    username: str


class TiktokProfileResponseProfile(TypedDict):
    user_id: str
    sec_uid: str | None
    username: str
    nickname: str | None
    url: str
    """Absolute URL."""
    bio: str | None
    bio_link: str | None
    avatar: str | None
    verified: bool
    private: bool
    organization: bool | None
    """Null when the account's type is not known."""
    language: str | None
    created_at: str | None
    """ISO 8601, UTC."""
    followers_count: int | None
    following_count: int | None
    likes_count: int | None
    videos_count: int | None


class TiktokProfileResponse(TypedDict):
    engine: Literal['tiktok']
    """Always "tiktok"."""
    family: Literal['social']
    """Always "social"."""
    query: TiktokProfileResponseQuery
    """The request as resolved, with defaults filled in."""
    profile: TiktokProfileResponseProfile


class TiktokVideosResponseQuery(TypedDict):
    username: str
    newer_than: str | None
    """Only items published at or after this time (ISO 8601, UTC) came back; null when unset."""


class TiktokVideosResponseProfile(TypedDict):
    user_id: str
    sec_uid: str | None
    username: str
    nickname: str | None
    url: str
    """Absolute URL."""
    bio: str | None
    bio_link: str | None
    avatar: str | None
    verified: bool
    private: bool
    organization: bool | None
    """Null when the account's type is not known."""
    language: str | None
    created_at: str | None
    """ISO 8601, UTC."""
    followers_count: int | None
    following_count: int | None
    likes_count: int | None
    videos_count: int | None


class TiktokVideosResponseResultsAuthor(TypedDict):
    user_id: str
    username: str
    nickname: str | None
    verified: bool | None
    avatar: str | None
    url: str
    """Absolute URL."""
    followers_count: int | None
    likes_count: int | None
    videos_count: int | None


class TiktokVideosResponseResultsMusic(TypedDict):
    music_id: str
    title: str | None
    author: str | None
    original: bool | None
    duration_ms: int | None


class TiktokVideosResponseResults(TypedDict):
    position: int
    video_id: str
    url: str
    """Absolute URL."""
    type: str | None
    """A photo post is a slideshow of images with a soundtrack. Null when not known."""
    description: str
    published_at: str | None
    """ISO 8601, UTC."""
    duration_ms: int | None
    cover: str | None
    images: list[str] | None
    """A photo post's slides; null when not known."""
    hashtags: list[str]
    mentions: list[str]
    language: str | None
    country: str | None
    is_ad: bool | None
    ai_generated: bool | None
    views_count: int | None
    likes_count: int | None
    comments_count: int | None
    shares_count: int | None
    saves_count: int | None
    reposts_count: int | None
    author: TiktokVideosResponseResultsAuthor
    music: TiktokVideosResponseResultsMusic | None


class TiktokVideosResponse(TypedDict):
    engine: Literal['tiktok']
    """Always "tiktok"."""
    family: Literal['video']
    """Always "video"."""
    query: TiktokVideosResponseQuery
    """The request as resolved, with defaults filled in."""
    profile: TiktokVideosResponseProfile
    """The account, with the Profile endpoint’s fields and exact counts."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """The account’s public posts, as its profile counts them. One request returns the most recent of them."""
    results: list[TiktokVideosResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


class TiktokHashtagResponseQuery(TypedDict):
    hashtag: str


class TiktokHashtagResponseHashtag(TypedDict):
    hashtag_id: str
    name: str
    url: str
    """Absolute URL."""
    description: str | None
    videos_count: int | None
    views_count: int | None


class TiktokHashtagResponseResultsAuthor(TypedDict):
    user_id: str
    username: str
    nickname: str | None
    verified: bool | None
    avatar: str | None
    url: str
    """Absolute URL."""
    followers_count: int | None
    likes_count: int | None
    videos_count: int | None


class TiktokHashtagResponseResultsMusic(TypedDict):
    music_id: str
    title: str | None
    author: str | None
    original: bool | None
    duration_ms: int | None


class TiktokHashtagResponseResults(TypedDict):
    position: int
    video_id: str
    url: str
    """Absolute URL."""
    type: str | None
    """A photo post is a slideshow of images with a soundtrack. Null when not known."""
    description: str
    published_at: str | None
    """ISO 8601, UTC."""
    duration_ms: int | None
    cover: str | None
    images: list[str] | None
    """A photo post's slides; null when not known."""
    hashtags: list[str]
    mentions: list[str]
    language: str | None
    country: str | None
    is_ad: bool | None
    ai_generated: bool | None
    views_count: int | None
    likes_count: int | None
    comments_count: int | None
    shares_count: int | None
    saves_count: int | None
    reposts_count: int | None
    author: TiktokHashtagResponseResultsAuthor
    music: TiktokHashtagResponseResultsMusic | None


class TiktokHashtagResponse(TypedDict):
    engine: Literal['tiktok']
    """Always "tiktok"."""
    family: Literal['video']
    """Always "video"."""
    query: TiktokHashtagResponseQuery
    """The request as resolved, with defaults filled in."""
    hashtag: TiktokHashtagResponseHashtag
    """hashtag_id, name, url, description, videos_count, and views_count (views of all its posts)."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Posts that use the hashtag, as TikTok counts them. One request returns the first 100 or so."""
    results: list[TiktokHashtagResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: None
    """Always null: the source shows one page."""


class TiktokSearchResponseQuery(TypedDict):
    q: str
    sort: str


class TiktokSearchResponseResultsAuthor(TypedDict):
    user_id: str
    username: str
    nickname: str | None
    verified: bool | None
    avatar: str | None
    url: str
    """Absolute URL."""
    followers_count: int | None
    likes_count: int | None
    videos_count: int | None


class TiktokSearchResponseResultsMusic(TypedDict):
    music_id: str
    title: str | None
    author: str | None
    original: bool | None
    duration_ms: int | None


class TiktokSearchResponseResults(TypedDict):
    position: int
    video_id: str
    url: str
    """Absolute URL."""
    type: str | None
    """A photo post is a slideshow of images with a soundtrack. Null when not known."""
    description: str
    published_at: str | None
    """ISO 8601, UTC."""
    duration_ms: int | None
    cover: str | None
    images: list[str] | None
    """A photo post's slides; null when not known."""
    hashtags: list[str]
    mentions: list[str]
    language: str | None
    country: str | None
    is_ad: bool | None
    ai_generated: bool | None
    views_count: int | None
    likes_count: int | None
    comments_count: int | None
    shares_count: int | None
    saves_count: int | None
    reposts_count: int | None
    author: TiktokSearchResponseResultsAuthor
    music: TiktokSearchResponseResultsMusic | None


class TiktokSearchResponse(TypedDict):
    engine: Literal['tiktok']
    """Always "tiktok"."""
    family: Literal['social']
    """Always "social"."""
    query: TiktokSearchResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[TiktokSearchResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class TiktokCommentsResponseQuery(TypedDict):
    video_id: str


class TiktokCommentsResponseResultsAuthor(TypedDict):
    user_id: str | None
    username: str
    nickname: str | None
    avatar: str | None
    url: str
    """Absolute URL."""


class TiktokCommentsResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    comment_id: str
    """TikTok's id for the comment."""
    text: str
    """The comment."""
    published_at: str | None
    """ISO 8601 UTC."""
    likes_count: int | None
    """Likes."""
    replies_count: int | None
    """Replies to it. Their text is not read."""
    author: TiktokCommentsResponseResultsAuthor
    """user_id, username, nickname, avatar, url."""


class TiktokCommentsResponse(TypedDict):
    engine: Literal['tiktok']
    """Always "tiktok"."""
    family: Literal['social']
    """Always "social"."""
    query: TiktokCommentsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[TiktokCommentsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class TrustpilotReviewsResponseQuery(TypedDict):
    domain: str
    stars: list[int] | None
    language: str | None
    sort: str | None
    date: str | None
    verified: bool
    replies: bool
    q: str | None
    topic: str | None
    newer_than: str | None
    """Only items published at or after this time (ISO 8601, UTC) came back; null when unset."""
    page: int


class TrustpilotReviewsResponseBusinessRatingDistribution(TypedDict):
    stars: int
    reviews_count: int
    percent: float


class TrustpilotReviewsResponseBusinessCategories(TypedDict):
    category: str
    name: str | None
    is_primary: bool


class TrustpilotReviewsResponseBusinessCategoryPath(TypedDict):
    category: str
    name: str | None


class TrustpilotReviewsResponseBusinessContact(TypedDict):
    email: str | None
    phone: str | None
    support_url: str | None
    address: str | None
    city: str | None
    zip_code: str | None
    country: str | None


class TrustpilotReviewsResponseBusinessVerification(TypedDict):
    payment_method: bool
    user_identity: bool
    google: bool
    persona: bool


class TrustpilotReviewsResponseBusinessReplyBehavior(TypedDict):
    negative_reply_rate: float | None
    average_days_to_reply: float | None
    negative_reviews_count: int | None
    negative_replies_count: int | None
    last_negative_reply_at: str | None


class TrustpilotReviewsResponseBusiness(TypedDict):
    business_id: str | None
    name: str | None
    domain: str | None
    profile_url: str | None
    website_url: str | None
    logo_url: str | None
    trust_score: float | None
    stars: float | None
    reviews_count: int | None
    review_count_last_12_months: int | None
    rating_distribution: list[TrustpilotReviewsResponseBusinessRatingDistribution] | None
    categories: list[TrustpilotReviewsResponseBusinessCategories]
    category_path: list[TrustpilotReviewsResponseBusinessCategoryPath]
    description: str | None
    country_code: str | None
    contact: TrustpilotReviewsResponseBusinessContact | None
    is_claimed: bool | None
    claimed_at: str | None
    is_closed: bool | None
    is_temporarily_closed: bool | None
    is_collecting_reviews: bool | None
    uses_paid_features: bool | None
    uses_ai_replies: bool | None
    has_incentivised_reviews: bool | None
    has_consumer_alert: bool | None
    verification: TrustpilotReviewsResponseBusinessVerification | None
    reply_behavior: TrustpilotReviewsResponseBusinessReplyBehavior | None
    locations_count: int | None


class TrustpilotReviewsResponseLanguages(TypedDict):
    code: str
    name: str | None
    reviews_count: int | None


class TrustpilotReviewsResponseAiSummaryTopics(TypedDict):
    topic: str
    name: str | None
    summary: str | None


class TrustpilotReviewsResponseAiSummary(TypedDict):
    text: str | None
    topics: list[TrustpilotReviewsResponseAiSummaryTopics]


class TrustpilotReviewsResponseSimilarBusinesses(TypedDict):
    business_id: str | None
    name: str | None
    domain: str | None
    profile_url: str | None
    logo_url: str | None
    trust_score: float | None
    stars: float | None
    reviews_count: int | None


class TrustpilotReviewsResponseResultsVerification(TypedDict):
    is_verified: bool
    level: str | None
    """Trustpilot's label: "verified", "invited", or "not-verified"."""
    source: str | None
    """Collection channel, e.g. "Organic", "BasicLink", "AFSv2"."""
    verification_source: str | None
    """What the verification rests on, e.g. "invitation"."""


class TrustpilotReviewsResponseResultsReviewer(TypedDict):
    reviewer_id: str | None
    name: str | None
    country: str | None
    reviews_count: int | None
    company_reviews_count: int | None
    """Reviews this reviewer has written of the same company, this one included."""
    image_url: str | None
    is_verified: bool | None
    profile_url: str | None


class TrustpilotReviewsResponseResultsReply(TypedDict):
    text: str
    published_at: str | None
    updated_at: str | None


class TrustpilotReviewsResponseResults(TypedDict):
    review_id: str
    title: str | None
    body: str | None
    rating: float | None
    author: str | None
    country: str | None
    published_at: str | None
    date_of_experience: str | None
    url: str
    """Absolute URL."""
    language: str | None
    updated_at: str | None
    likes_count: int | None
    is_pending: bool | None
    """True while Trustpilot is still checking the review. Null when the page does not say."""
    is_merged: bool | None
    """True for a review carried over from a profile merged into this one. Null when the page does not say."""
    verification: TrustpilotReviewsResponseResultsVerification | None
    reviewer: TrustpilotReviewsResponseResultsReviewer | None
    reply: TrustpilotReviewsResponseResultsReply | None


class TrustpilotReviewsResponse(TypedDict):
    engine: Literal['trustpilot']
    """Always "trustpilot"."""
    family: Literal['reviews']
    """Always "reviews"."""
    query: TrustpilotReviewsResponseQuery
    """The request as resolved, with defaults filled in."""
    business: TrustpilotReviewsResponseBusiness | None
    """The profile: business_id, trust_score, rating_distribution, categories, contact, claim status, reply_behavior."""
    languages: list[TrustpilotReviewsResponseLanguages]
    """Languages the profile has reviews in: code, name, reviews_count. Pass a code as language."""
    ai_summary: TrustpilotReviewsResponseAiSummary | None
    """Trustpilot's review summary: text, and topics[] {topic, name, summary}. Pass a topic as topic."""
    similar_businesses: list[TrustpilotReviewsResponseSimilarBusinesses]
    """Profiles Trustpilot lists as similar: business_id, name, domain, trust_score, reviews_count."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Reviews matching the filters, from Trustpilot's pagination block."""
    results: list[TrustpilotReviewsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class TrustpilotSearchResponseQuery(TypedDict):
    q: str
    claimed: bool
    min_trust_score: str | None
    min_reviews: int | None
    page: int


class TrustpilotSearchResponseCategories(TypedDict):
    category: str
    name: str | None
    top_level_name: str | None


class TrustpilotSearchResponseResultsLocation(TypedDict):
    address: str | None
    city: str | None
    zip_code: str | None
    country: str | None


class TrustpilotSearchResponseResultsContact(TypedDict):
    email: str | None
    phone: str | None


class TrustpilotSearchResponseResultsCategories(TypedDict):
    category: str
    name: str | None
    is_primary: bool


class TrustpilotSearchResponseResults(TypedDict):
    business_id: str | None
    name: str | None
    domain: str | None
    profile_url: str | None
    website_url: str | None
    logo_url: str | None
    trust_score: float | None
    stars: float | None
    reviews_count: int | None
    location: TrustpilotSearchResponseResultsLocation | None
    contact: TrustpilotSearchResponseResultsContact | None
    categories: list[TrustpilotSearchResponseResultsCategories]
    is_recommended: bool | None


class TrustpilotSearchResponse(TypedDict):
    engine: Literal['trustpilot']
    """Always "trustpilot"."""
    family: Literal['reviews']
    """Always "reviews"."""
    query: TrustpilotSearchResponseQuery
    """The request as resolved, with defaults filled in."""
    categories: list[TrustpilotSearchResponseCategories]
    """Categories that match q: category, name, top_level_name."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Businesses that match, from Trustpilot's pagination block."""
    results: list[TrustpilotSearchResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class TrustpilotCategoriesResponseQuery(TypedDict):
    category: str
    country: str | None
    sort: str | None
    claimed: bool
    min_trust_score: str | None
    page: int


class TrustpilotCategoriesResponseCategory(TypedDict):
    category: str
    name: str | None
    parent_category: str | None
    businesses_count: int | None
    url: str
    """Absolute URL."""


class TrustpilotCategoriesResponseParent(TypedDict):
    category: str
    name: str | None
    parent_category: str | None
    businesses_count: int | None
    url: str
    """Absolute URL."""


class TrustpilotCategoriesResponseTopLevel(TypedDict):
    category: str
    name: str | None
    parent_category: str | None
    businesses_count: int | None
    url: str
    """Absolute URL."""


class TrustpilotCategoriesResponseSubcategories(TypedDict):
    category: str
    name: str | None
    parent_category: str | None
    businesses_count: int | None
    url: str
    """Absolute URL."""


class TrustpilotCategoriesResponseSiblings(TypedDict):
    category: str
    name: str | None
    parent_category: str | None
    businesses_count: int | None
    url: str
    """Absolute URL."""


class TrustpilotCategoriesResponseResultsLocation(TypedDict):
    address: str | None
    city: str | None
    zip_code: str | None
    country: str | None


class TrustpilotCategoriesResponseResultsContact(TypedDict):
    email: str | None
    phone: str | None


class TrustpilotCategoriesResponseResultsCategories(TypedDict):
    category: str
    name: str | None
    is_primary: bool


class TrustpilotCategoriesResponseResults(TypedDict):
    business_id: str | None
    name: str | None
    domain: str | None
    profile_url: str | None
    website_url: str | None
    logo_url: str | None
    trust_score: float | None
    stars: float | None
    reviews_count: int | None
    location: TrustpilotCategoriesResponseResultsLocation | None
    contact: TrustpilotCategoriesResponseResultsContact | None
    categories: list[TrustpilotCategoriesResponseResultsCategories]
    is_recommended: bool | None


class TrustpilotCategoriesResponse(TypedDict):
    engine: Literal['trustpilot']
    """Always "trustpilot"."""
    family: Literal['reviews']
    """Always "reviews"."""
    query: TrustpilotCategoriesResponseQuery
    """The request as resolved, with defaults filled in."""
    category: TrustpilotCategoriesResponseCategory
    """The category: category, name, parent_category, businesses_count, url."""
    parent: TrustpilotCategoriesResponseParent | None
    """Its parent category, same shape."""
    top_level: TrustpilotCategoriesResponseTopLevel | None
    """Its top-level category, same shape."""
    subcategories: list[TrustpilotCategoriesResponseSubcategories]
    """Categories under it."""
    siblings: list[TrustpilotCategoriesResponseSiblings]
    """Categories beside it under the same parent."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Businesses in the category after filters, from Trustpilot's pagination block."""
    results: list[TrustpilotCategoriesResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class TwitterSearchResponseQuery(TypedDict):
    q: str
    sort: str
    media: str | None


class TwitterSearchResponseResultsAuthor(TypedDict):
    user_id: str | None
    username: str | None
    """The handle, without @: x.com/<username>."""
    name: str | None
    image: str | None
    verified: bool | None


class TwitterSearchResponseResultsMedia(TypedDict):
    type: str
    """"photo", "video" or "animated_gif"."""
    url: str
    """The photo, or a video's preview image."""
    video_url: str | None
    """The video file; null for a photo."""
    width: int | None
    height: int | None


class TwitterSearchResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    post_id: str
    """The post's numeric id; send it to Posts or Replies as `post`."""
    url: str
    """The post's page on X."""
    text: str
    """The text."""
    author: TwitterSearchResponseResultsAuthor
    """user_id, username, name, image, verified."""
    published_at: str | None
    """ISO 8601 UTC."""
    lang: str | None
    """The language X detected, such as `en`."""
    likes: int | None
    """Likes."""
    reposts: int | None
    """Reposts."""
    replies: int | None
    """Replies."""
    quotes: int | None
    """Quote posts."""
    bookmarks: int | None
    """Bookmarks."""
    views: int | None
    """Views; null where X shows none."""
    is_reply: bool | None
    """A reply to another post."""
    in_reply_to_id: str | None
    """The post this one answers."""
    conversation_id: str | None
    """The thread's first post."""
    pinned: bool | None
    """Pinned to the top of the account; null outside an account's posts."""
    media: list[TwitterSearchResponseResultsMedia]
    """Photos and videos: type, url, video_url (the video file), width, height."""


class TwitterSearchResponse(TypedDict):
    engine: Literal['twitter']
    """Always "twitter"."""
    family: Literal['social']
    """Always "social"."""
    query: TwitterSearchResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[TwitterSearchResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class TwitterProfileResponseQuery(TypedDict):
    username: str


class TwitterProfileResponseProfile(TypedDict):
    user_id: str
    username: str
    url: str
    """Absolute URL."""
    name: str | None
    bio: str | None
    location: str | None
    website: str | None
    image: str | None
    banner: str | None
    joined_at: str | None
    """ISO 8601, UTC."""
    followers: int | None
    following: int | None
    posts_count: int | None
    media_count: int | None
    verified: bool | None
    private: bool | None
    pinned_post_ids: list[str]


class TwitterProfileResponse(TypedDict):
    engine: Literal['twitter']
    """Always "twitter"."""
    family: Literal['social']
    """Always "social"."""
    query: TwitterProfileResponseQuery
    """The request as resolved, with defaults filled in."""
    profile: TwitterProfileResponseProfile


class TwitterPostsResponseQuery(TypedDict):
    username: str
    replies: bool


class TwitterPostsResponseResultsAuthor(TypedDict):
    user_id: str | None
    username: str | None
    """The handle, without @: x.com/<username>."""
    name: str | None
    image: str | None
    verified: bool | None


class TwitterPostsResponseResultsMedia(TypedDict):
    type: str
    """"photo", "video" or "animated_gif"."""
    url: str
    """The photo, or a video's preview image."""
    video_url: str | None
    """The video file; null for a photo."""
    width: int | None
    height: int | None


class TwitterPostsResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    post_id: str
    """The post's numeric id; send it to Posts or Replies as `post`."""
    url: str
    """The post's page on X."""
    text: str
    """The text."""
    author: TwitterPostsResponseResultsAuthor
    """user_id, username, name, image, verified."""
    published_at: str | None
    """ISO 8601 UTC."""
    lang: str | None
    """The language X detected, such as `en`."""
    likes: int | None
    """Likes."""
    reposts: int | None
    """Reposts."""
    replies: int | None
    """Replies."""
    quotes: int | None
    """Quote posts."""
    bookmarks: int | None
    """Bookmarks."""
    views: int | None
    """Views; null where X shows none."""
    is_reply: bool | None
    """A reply to another post."""
    in_reply_to_id: str | None
    """The post this one answers."""
    conversation_id: str | None
    """The thread's first post."""
    pinned: bool | None
    """Pinned to the top of the account; null outside an account's posts."""
    media: list[TwitterPostsResponseResultsMedia]
    """Photos and videos: type, url, video_url (the video file), width, height."""


class TwitterPostsResponse(TypedDict):
    engine: Literal['twitter']
    """Always "twitter"."""
    family: Literal['social']
    """Always "social"."""
    query: TwitterPostsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[TwitterPostsResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class TwitterPostResponseQuery(TypedDict):
    post_id: str


class TwitterPostResponsePostAuthor(TypedDict):
    user_id: str | None
    username: str | None
    """The handle, without @: x.com/<username>."""
    name: str | None
    image: str | None
    verified: bool | None


class TwitterPostResponsePostMedia(TypedDict):
    type: str
    """"photo", "video" or "animated_gif"."""
    url: str
    """The photo, or a video's preview image."""
    video_url: str | None
    """The video file; null for a photo."""
    width: int | None
    height: int | None


class TwitterPostResponsePost(TypedDict):
    post_id: str
    """The post's numeric id: x.com/i/status/<post_id> opens it."""
    url: str
    """Absolute URL."""
    text: str
    author: TwitterPostResponsePostAuthor
    published_at: str | None
    """ISO 8601, UTC."""
    lang: str | None
    likes: int | None
    reposts: int | None
    replies: int | None
    quotes: int | None
    bookmarks: int | None
    views: int | None
    is_reply: bool | None
    in_reply_to_id: str | None
    """The post this one answers; null when it starts a thread, or when the source does not say."""
    conversation_id: str | None
    """The thread's first post."""
    pinned: bool | None
    """Pinned to the top of the account; null outside an account's posts."""
    media: list[TwitterPostResponsePostMedia]


class TwitterPostResponse(TypedDict):
    engine: Literal['twitter']
    """Always "twitter"."""
    family: Literal['social']
    """Always "social"."""
    query: TwitterPostResponseQuery
    """The request as resolved, with defaults filled in."""
    post: TwitterPostResponsePost


class TwitterRepliesResponseQuery(TypedDict):
    post_id: str


class TwitterRepliesResponseResultsAuthor(TypedDict):
    user_id: str | None
    username: str | None
    """The handle, without @: x.com/<username>."""
    name: str | None
    image: str | None
    verified: bool | None


class TwitterRepliesResponseResultsMedia(TypedDict):
    type: str
    """"photo", "video" or "animated_gif"."""
    url: str
    """The photo, or a video's preview image."""
    video_url: str | None
    """The video file; null for a photo."""
    width: int | None
    height: int | None


class TwitterRepliesResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    post_id: str
    """The post's numeric id; send it to Posts or Replies as `post`."""
    url: str
    """The post's page on X."""
    text: str
    """The text."""
    author: TwitterRepliesResponseResultsAuthor
    """user_id, username, name, image, verified."""
    published_at: str | None
    """ISO 8601 UTC."""
    lang: str | None
    """The language X detected, such as `en`."""
    likes: int | None
    """Likes."""
    reposts: int | None
    """Reposts."""
    replies: int | None
    """Replies."""
    quotes: int | None
    """Quote posts."""
    bookmarks: int | None
    """Bookmarks."""
    views: int | None
    """Views; null where X shows none."""
    is_reply: bool | None
    """A reply to another post."""
    in_reply_to_id: str | None
    """The post this one answers."""
    conversation_id: str | None
    """The thread's first post."""
    pinned: bool | None
    """Pinned to the top of the account; null outside an account's posts."""
    media: list[TwitterRepliesResponseResultsMedia]
    """Photos and videos: type, url, video_url (the video file), width, height."""


class TwitterRepliesResponse(TypedDict):
    engine: Literal['twitter']
    """Always "twitter"."""
    family: Literal['social']
    """Always "social"."""
    query: TwitterRepliesResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[TwitterRepliesResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class TwitterFollowersResponseQuery(TypedDict):
    username: str


class TwitterFollowersResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    user_id: str | None
    """X's numeric account id."""
    username: str
    """The handle, without @."""
    url: str
    """The account's page on X."""
    name: str | None
    """The display name."""
    bio: str | None
    """The bio."""
    location: str | None
    """The location the account gives."""
    image: str | None
    """The profile picture, full size."""
    joined_at: str | None
    """When the account was created, ISO 8601 UTC."""
    followers: int | None
    """Followers."""
    following: int | None
    """Accounts it follows."""
    verified: bool | None
    """Shows a verified badge."""


class TwitterFollowersResponse(TypedDict):
    engine: Literal['twitter']
    """Always "twitter"."""
    family: Literal['social']
    """Always "social"."""
    query: TwitterFollowersResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[TwitterFollowersResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class TwitterFollowingResponseQuery(TypedDict):
    username: str


class TwitterFollowingResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    user_id: str | None
    """X's numeric account id."""
    username: str
    """The handle, without @."""
    url: str
    """The account's page on X."""
    name: str | None
    """The display name."""
    bio: str | None
    """The bio."""
    location: str | None
    """The location the account gives."""
    image: str | None
    """The profile picture, full size."""
    joined_at: str | None
    """When the account was created, ISO 8601 UTC."""
    followers: int | None
    """Followers."""
    following: int | None
    """Accounts it follows."""
    verified: bool | None
    """Shows a verified badge."""


class TwitterFollowingResponse(TypedDict):
    engine: Literal['twitter']
    """Always "twitter"."""
    family: Literal['social']
    """Always "social"."""
    query: TwitterFollowingResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[TwitterFollowingResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class TwitterUsersResponseQuery(TypedDict):
    q: str


class TwitterUsersResponseResults(TypedDict):
    position: int
    """Order across pages, from 1."""
    user_id: str | None
    """X's numeric account id."""
    username: str
    """The handle, without @."""
    url: str
    """The account's page on X."""
    name: str | None
    """The display name."""
    bio: str | None
    """The bio."""
    location: str | None
    """The location the account gives."""
    image: str | None
    """The profile picture, full size."""
    joined_at: str | None
    """When the account was created, ISO 8601 UTC."""
    followers: int | None
    """Followers."""
    following: int | None
    """Accounts it follows."""
    verified: bool | None
    """Shows a verified badge."""


class TwitterUsersResponse(TypedDict):
    engine: Literal['twitter']
    """Always "twitter"."""
    family: Literal['social']
    """Always "social"."""
    query: TwitterUsersResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: None
    """Always null: the source does not show a total."""
    results: list[TwitterUsersResponseResults]
    """This page of results. Item shape is below."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""


class YoutubeSearchResponseQuery(TypedDict):
    q: str
    type: str
    sort_by: str
    upload_date: str | None
    duration: str | None


class YoutubeSearchResponseResultsVideoChannel(TypedDict):
    channel_id: str | None
    name: str | None
    handle: str | None
    url: str | None
    verified: bool | None


class YoutubeSearchResponseResultsVideo(TypedDict):
    type: Literal['video']
    position: int
    video_id: str
    title: str
    url: str
    """Absolute URL."""
    thumbnail: str | None
    duration: str | None
    """As YouTube prints it, "1:00:06". Null on a live stream."""
    duration_seconds: int | None
    views: int | None
    published: str | None
    """As YouTube prints it, "6 years ago"."""
    published_at: str | None
    """When, counted back from the age YouTube prints; estimated to `published_precision`."""
    published_precision: str | None
    snippet: str | None
    live: bool | None
    channel: YoutubeSearchResponseResultsVideoChannel | None


class YoutubeSearchResponseResultsChannel(TypedDict):
    type: Literal['channel']
    position: int
    channel_id: str
    name: str
    handle: str | None
    url: str
    """Absolute URL."""
    thumbnail: str | None
    description: str | None
    subscribers: int | None
    verified: bool


class YoutubeSearchResponseResultsPlaylistChannel(TypedDict):
    channel_id: str | None
    name: str | None
    handle: str | None
    url: str | None
    verified: bool | None


class YoutubeSearchResponseResultsPlaylist(TypedDict):
    type: Literal['playlist']
    position: int
    playlist_id: str
    title: str
    url: str
    """Absolute URL."""
    thumbnail: str | None
    videos_count: int | None
    channel: YoutubeSearchResponseResultsPlaylistChannel | None


class YoutubeSearchResponse(TypedDict):
    engine: Literal['youtube']
    """Always "youtube"."""
    family: Literal['video']
    """Always "video"."""
    query: YoutubeSearchResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """YouTube’s estimate of how many results the search has."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""
    results: list[YoutubeSearchResponseResultsVideo | YoutubeSearchResponseResultsChannel | YoutubeSearchResponseResultsPlaylist]
    """This page of results. Item shape is below."""


class YoutubeVideoResponseQuery(TypedDict):
    video_id: str


class YoutubeVideoResponseVideoChannel(TypedDict):
    channel_id: str | None
    name: str | None
    handle: str | None
    url: str | None
    verified: bool | None
    subscribers: int | None


class YoutubeVideoResponseVideo(TypedDict):
    video_id: str
    title: str
    url: str
    """Absolute URL."""
    description: str | None
    duration: str | None
    """As YouTube prints it, "1:00:06". Null on a live stream."""
    duration_seconds: int | None
    views: int | None
    likes: int | None
    comments_count: int | None
    """Rounded as YouTube prints it beside the comments, 9.5K."""
    published_at: str | None
    category: str | None
    keywords: list[str]
    thumbnail: str | None
    live: bool | None
    family_safe: bool | None
    unlisted: bool | None
    channel: YoutubeVideoResponseVideoChannel


class YoutubeVideoResponse(TypedDict):
    engine: Literal['youtube']
    """Always "youtube"."""
    family: Literal['video']
    """Always "video"."""
    query: YoutubeVideoResponseQuery
    """The request as resolved, with defaults filled in."""
    video: YoutubeVideoResponseVideo


class YoutubeChannelResponseQuery(TypedDict):
    channel: str
    """The channel's path: @handle or channel/UC…."""
    newer_than: str | None
    """Only items published at or after this time (ISO 8601, UTC) came back; null when unset."""


class YoutubeChannelResponseResults(TypedDict):
    position: int
    """1-based rank across pages, newest first."""
    video_id: str
    """Pass it to Video, Comments, or Transcript."""
    title: str
    """Video title."""
    url: str
    """Link to the video."""
    thumbnail: str | None
    """The largest picture YouTube lists for the video."""
    duration: str | None
    """Length as printed, such as 40:44."""
    duration_seconds: int | None
    """duration in seconds."""
    views: int | None
    """Views, rounded as YouTube prints them (2.7M)."""
    published: str | None
    """Age as YouTube prints it, such as 4 weeks ago."""
    published_at: str | None
    """When, counted back from the age YouTube prints; estimated to `published_precision`."""
    published_precision: str | None


class YoutubeChannelResponseChannel(TypedDict):
    channel_id: str
    name: str
    handle: str | None
    url: str
    """Absolute URL."""
    description: str | None
    subscribers: int | None
    videos_count: int | None
    avatar: str | None
    banner: str | None
    keywords: str | None
    family_safe: bool | None
    rss_url: str | None


class YoutubeChannelResponse(TypedDict):
    engine: Literal['youtube']
    """Always "youtube"."""
    family: Literal['video']
    """Always "video"."""
    query: YoutubeChannelResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """Always null: the source does not show a total."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""
    results: list[YoutubeChannelResponseResults]
    """This page of results. Item shape is below."""
    channel: YoutubeChannelResponseChannel | None
    """channel_id, name, handle, url, description, subscribers and videos_count (rounded as printed), avatar, banner, keywords, family_safe, rss_url. Null on a continued page."""


class YoutubeCommentsResponseQuery(TypedDict):
    video_id: str
    sort_by: str


class YoutubeCommentsResponseResultsAuthor(TypedDict):
    channel_id: str | None
    name: str | None
    verified: bool | None
    creator: bool | None
    """The video's own channel wrote it; null when not known."""


class YoutubeCommentsResponseResults(TypedDict):
    position: int
    """1-based rank across pages."""
    comment_id: str
    """YouTube's id for the comment."""
    text: str
    """The comment, with its line breaks."""
    published: str | None
    """Age as YouTube prints it, such as 7 years ago (edited)."""
    published_at: str | None
    """When, counted back from the age YouTube prints; estimated to `published_precision`."""
    published_precision: str | None
    likes: int
    """Likes, rounded as YouTube prints them (14K)."""
    replies_count: int
    """Replies under the comment. The replies themselves are not returned."""
    author: YoutubeCommentsResponseResultsAuthor
    """channel_id, name (the @handle), verified, creator (true for the video's own channel)."""


class YoutubeCommentsResponse(TypedDict):
    engine: Literal['youtube']
    """Always "youtube"."""
    family: Literal['video']
    """Always "video"."""
    query: YoutubeCommentsResponseQuery
    """The request as resolved, with defaults filled in."""
    count: int
    """Length of results[]."""
    total_results: int | None
    """The video’s comment count, replies included. Null on a continued page."""
    next_cursor: str | None
    """Send it back as `cursor`, with the same other parameters, for the next page. Null on the last page."""
    results: list[YoutubeCommentsResponseResults]
    """This page of results. Item shape is below."""


class YoutubeTranscriptResponseQuery(TypedDict):
    video_id: str
    language: str | None


class YoutubeTranscriptResponseTranscriptSegments(TypedDict):
    start_ms: int
    duration_ms: int
    text: str


class YoutubeTranscriptResponseTranscript(TypedDict):
    language: str
    kind: str
    text: str
    segments: list[YoutubeTranscriptResponseTranscriptSegments]


class YoutubeTranscriptResponse(TypedDict):
    engine: Literal['youtube']
    """Always "youtube"."""
    family: Literal['video']
    """Always "video"."""
    query: YoutubeTranscriptResponseQuery
    """The request as resolved, with defaults filled in."""
    transcript: YoutubeTranscriptResponseTranscript


class Amazon:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def search(
        self,
        *,
        q: str | None = None,
        category_id: str | None = None,
        seller_id: str | None = None,
        sort_by: str | None = None,
        min_price: float | str | None = None,
        max_price: float | str | None = None,
        brand: str | None = None,
        prime: bool | None = None,
        min_rating: float | str | None = None,
        condition: str | None = None,
        deals: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonSearchResponse:
        """Products: `GET /v1/amazon/search`

        q maps to Amazon's k parameter. category_id limits results to one browse node; seller_id to one seller's listings, as on their storefront. Price, brand, Prime, rating, condition, and deal filters map to Amazon's own search refinements. Sponsored cards are kept and flagged with sponsored: true.

        - GET /v1/amazon/search?q=mechanical+keyboard

        - GET /v1/amazon/search?category_id=12879431&sort_by=reviews

        - GET /v1/amazon/search?q=wireless+mouse&brand=Logitech&max_price=30&prime=true

        - GET /v1/amazon/search?seller_id=AWZI6BA70DZZD

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            q: Product keyword. Required unless `category_id` or `seller_id` is set.
            category_id: Numeric browse node, e.g. `12879431`, from `GET /v1/amazon/categories` or a best-seller page.
            seller_id: Only this seller's listings, e.g. `AWZI6BA70DZZD`, from `offers[].seller.seller_id` or a product's `sold_by`. Sponsored cards are dropped.
            sort_by: `relevance` (default), `price_low_to_high`, `price_high_to_low`, `reviews`, `newest`, or `best_sellers`.
            min_price: Lowest price, in the marketplace currency.
            max_price: Highest price, in the marketplace currency.
            brand: Brand name, e.g. `Logitech`. No commas.
            prime: `true` for Prime-eligible items only. Amazon US only; other countries return 400.
            min_rating: `4` for Amazon's 4 Stars & Up filter.
            condition: `new`, `used`, or `renewed`. A condition the marketplace does not offer returns 400.
            deals: `coupons`, `todays_deals`, or `all_discounts`.
            page: Page to open, 1 to 10. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Delivery postal code in that country, e.g. `10001`. Prices, stock, delivery dates, and the buy-box seller follow it. A call with it is billed at the endpoint's delivery-postcode rate.
        """
        return self.get('/v1/amazon/search', {'q': q, 'category_id': category_id, 'seller_id': seller_id, 'sort_by': sort_by, 'min_price': min_price, 'max_price': max_price, 'brand': brand, 'prime': prime, 'min_rating': min_rating, 'condition': condition, 'deals': deals, 'page': page, 'cursor': cursor, 'country': country, 'zip_code': zip_code})

    def product(
        self,
        *,
        asin: str,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonProductResponse:
        """Product Details: `GET /v1/amazon/product`

        Price, availability, monthly sales, Amazon's review summary with the aspects reviews mention, gallery, bullets, description, breadcrumb categories, best-sellers rank, specification tables, identifiers, variants, and book formats from one product page.

        - GET /v1/amazon/product?asin=B0CF3VGQFL

        Response time: 2–5 s typical, 60 s limit. Page fetch.

        Args:
            asin: 10-character Amazon ASIN.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Delivery postal code in that country, e.g. `10001`. Prices, stock, delivery dates, and the buy-box seller follow it. A call with it is billed at the endpoint's delivery-postcode rate.
        """
        return self.get('/v1/amazon/product', {'asin': asin, 'country': country, 'zip_code': zip_code})

    def reviews(
        self,
        *,
        asin: str,
        country: str,
        zip_code: str | None = None,
    ) -> AmazonReviewsResponse:
        """Reviews: `GET /v1/amazon/reviews`

        Reads the reviews a product page shows, up to about 13. country=us is not supported: it returns 400 without a charge. The other nine marketplaces work. The product page shows only its top reviews, so there is no page parameter.

        - GET /v1/amazon/reviews?asin=B0CF3VGQFL&country=ca

        Response time: 2–4 s typical, 60 s limit. Page fetch.

        Args:
            asin: 10-character Amazon ASIN.
            country: Marketplace: `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. `us` is not supported.
            zip_code: Delivery postal code in that country, e.g. `10001`. Prices, stock, delivery dates, and the buy-box seller follow it. A call with it is billed at the endpoint's delivery-postcode rate.
        """
        return self.get('/v1/amazon/reviews', {'asin': asin, 'country': country, 'zip_code': zip_code})

    def offers(
        self,
        *,
        asin: str,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonOffersResponse:
        """Offers: `GET /v1/amazon/offers`

        Reads Amazon's all-offers panel: condition, price, delivery, ships-from, and the seller with their rating.

        - GET /v1/amazon/offers?asin=1098145356

        Response time: 2–4 s typical, 60 s limit. Page fetch.

        Args:
            asin: 10-character Amazon ASIN.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Delivery postal code in that country, e.g. `10001`. Prices, stock, delivery dates, and the buy-box seller follow it. A call with it is billed at the endpoint's delivery-postcode rate.
        """
        return self.get('/v1/amazon/offers', {'asin': asin, 'country': country, 'zip_code': zip_code})

    def lookup(
        self,
        *,
        gtin: str,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonLookupResponse:
        """GTIN Lookup: `GET /v1/amazon/lookup`

        Searches amazon.com for the barcode and returns the matching product cards.

        - GET /v1/amazon/lookup?gtin=9781098145354

        Response time: 2–4 s typical, 60 s limit. Page fetch.

        Args:
            gtin: UPC (12), EAN (13), GTIN-8, GTIN-14, or ISBN-10.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Delivery postal code in that country, e.g. `10001`. Prices, stock, delivery dates, and the buy-box seller follow it. A call with it is billed at the endpoint's delivery-postcode rate.
        """
        return self.get('/v1/amazon/lookup', {'gtin': gtin, 'country': country, 'zip_code': zip_code})

    def seller(
        self,
        *,
        seller_id: str,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonSellerResponse:
        """Seller Profiles: `GET /v1/amazon/seller`

        Reads the seller's page. seller_id comes from GET /v1/amazon/offers.

        - GET /v1/amazon/seller?seller_id=AWZI6BA70DZZD

        Response time: 1–3 s typical, 60 s limit. Page fetch.

        Args:
            seller_id: Amazon seller id, e.g. `A245R8VFMDKNT1`, from an offer's `seller.seller_id`.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Delivery postal code in that country, e.g. `10001`. Prices, stock, delivery dates, and the buy-box seller follow it. A call with it is billed at the endpoint's delivery-postcode rate.
        """
        return self.get('/v1/amazon/seller', {'seller_id': seller_id, 'country': country, 'zip_code': zip_code})

    def bestsellers(
        self,
        *,
        category: str,
        node_id: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonBestsellersResponse:
        """Best Sellers: `GET /v1/amazon/bestsellers`

        Reads one Best Sellers page: 30 ranked products per page, 2 pages per category, plus its subcategories.

        - GET /v1/amazon/bestsellers?category=electronics

        - GET /v1/amazon/bestsellers?category=electronics&node_id=281407&page=2

        Response time: 1–3 s typical, 60 s limit. Page fetch.

        Args:
            category: Best-seller slug, e.g. `electronics` or `books`.
            node_id: Subcategory node from `subcategories[]`.
            page: Amazon ranks 30 a page, 60 in all. Page to open, 1 to 2. Default 1. Send `page` or `cursor`, not both.
            cursor: Amazon ranks 30 a page, 60 in all. `next_cursor` from the previous response. Send it with the same other parameters.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Accepted and ignored: best-seller lists are read without a delivery postcode, at the usual rate.
        """
        return self.get('/v1/amazon/bestsellers', {'category': category, 'node_id': node_id, 'page': page, 'cursor': cursor, 'country': country, 'zip_code': zip_code})

    def categories(
        self,
        *,
        category: str | None = None,
        node_id: str | None = None,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonCategoriesResponse:
        """Categories: `GET /v1/amazon/categories`

        Without parameters, lists top-level departments. With category and node_id, lists that node's children.

        - GET /v1/amazon/categories

        - GET /v1/amazon/categories?category=electronics

        Response time: 1–3 s typical, 60 s limit. Page fetch.

        Args:
            category: Department slug. Omit for the top level.
            node_id: Subcategory node. Needs `category`.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Accepted and ignored: best-seller lists are read without a delivery postcode, at the usual rate.
        """
        return self.get('/v1/amazon/categories', {'category': category, 'node_id': node_id, 'country': country, 'zip_code': zip_code})


class Ap:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def search(
        self,
        *,
        q: str | None = None,
        section: str | None = None,
        topic: str | None = None,
        sort: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> ApSearchResponse:
        """Headlines: `GET /v1/ap/search`

        Pass q, section, or topic, not several. Search pages with page (1 to 20) or cursor. A section or topic hub is one page, so it takes neither. Listing authors[] is empty. Search cards carry a summary; section and topic cards rarely do.

        - GET /v1/ap/search

        - GET /v1/ap/search?section=us-news

        - GET /v1/ap/search?q=hurricane&sort=newest&page=1

        Response time: 1–2 s typical, 60 s limit. Page fetch.

        Args:
            q: Site search. Omit for a section or topic hub. Do not send `section` or `topic` with `q`.
            section: `world-news` (default), `us-news`, `politics`, `business`, `technology`, `science`, `health`, `sports`, `entertainment`, `oddities`, `lifestyle`, `climate-and-environment`, or `religion`.
            topic: `apnews.com/hub/` slug. Mutually exclusive with `section` and `q`.
            sort: With `q`: `relevance`, `newest`, or `oldest`.
            page: With `q` only; a section or topic hub is one page. Page to open, 1 to 20. Default 1. Send `page` or `cursor`, not both.
            cursor: With `q` only; a section or topic hub is one page. `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/ap/search', {'q': q, 'section': section, 'topic': topic, 'sort': sort, 'page': page, 'cursor': cursor})

    def article(
        self,
        *,
        url: str,
    ) -> ApArticleResponse:
        """Articles: `GET /v1/ap/article`

        url must be an https://apnews.com/article/ link. Authors and tags live on this page.

        - GET /v1/ap/article?url=

        - access is always free. highlights is always empty.

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            url: Article URL, usually a `url` from a search result on this API.
        """
        return self.get('/v1/ap/article', {'url': url})


class Bloomberg:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def search(
        self,
        *,
        q: str | None = None,
        section: str | None = None,
        sort: str | None = None,
        type: str | None = None,
        time: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> BloombergSearchResponse:
        """Headlines: `GET /v1/bloomberg/search`

        Omit q for a section rail (latest by default). With q, page is 1 to 50. Either way, next_cursor sent back as cursor opens the next page. Search hits may have premium: null.

        - GET /v1/bloomberg/search

        - GET /v1/bloomberg/search?section=markets

        - GET /v1/bloomberg/search?q=inflation&sort=newest&page=1

        Response time: 1–2 s typical, 40 s limit. Page fetch.

        Args:
            q: Site search. Omit for a section rail. Send `q` or `section`, not both.
            section: `latest` (default), `markets`, `economics`, `technology`, `politics`, `industries`, `finance`, `wealth`, `pursuits`, `green`, `crypto`, `ai`, `opinion`, `businessweek`, `deals`, or `citylab`.
            sort: With `q`: `relevance`, `newest`, or `oldest`.
            type: With `q`: `article`, `video`, `audio`, `graphics`, or `businessweek`.
            time: With `q`: `1d`, `1w`, or `1m`.
            page: With `q`: page to open, 1 to 50. Default 1. A section rail pages by `cursor` only. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response, to open the next page of a search or a section rail.
        """
        return self.get('/v1/bloomberg/search', {'q': q, 'section': section, 'sort': sort, 'type': type, 'time': time, 'page': page, 'cursor': cursor})

    def article(
        self,
        *,
        url: str,
    ) -> BloombergArticleResponse:
        """Articles: `GET /v1/bloomberg/article`

        url must be a bloomberg.com /news/articles/ link. Metered stories return public paragraphs and body_truncated true.

        - GET /v1/bloomberg/article?url=

        - Read article.paragraphs, access, and body_truncated.

        Response time: 1–3 s typical, 40 s limit. Page fetch.

        Args:
            url: Article URL, usually a `url` from a search result on this API.
        """
        return self.get('/v1/bloomberg/article', {'url': url})


class Facebook:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def page(
        self,
        *,
        page: str,
    ) -> FacebookPageResponse:
        """Pages: `GET /v1/facebook/page`

        page takes a username such as NASA, a numeric id, or a facebook.com link, profile.php?id= links included. A business's intro adds its phone, email, address, price range, and rating. page_id is the id the Ad Library knows the Page by: pass it to Ads for the Page's ads. A Page or profile that does not exist, or is not public, returns 404.

        - GET /v1/facebook/page?page=NASA

        - GET /v1/facebook/page?page=https://www.facebook.com/BluestoneLane

        Response time: 1–6 s typical, 40 s limit. Page fetch.

        Args:
            page: The Page's or profile's username, such as `NASA`, its numeric id, or a facebook.com link to it.
        """
        return self.get('/v1/facebook/page', {'page': page})

    def posts(
        self,
        *,
        page: str,
        newer_than: str | None = None,
        cursor: str | None = None,
    ) -> FacebookPostsResponse:
        """Posts: `GET /v1/facebook/posts`

        page takes the same username, id, or link as Pages. Each request returns about ten posts, newest first; send next_cursor back as cursor for the ten before them. Reaction, comment, and share counts are exact. Photos and videos come with their links, which Facebook signs and which stop working after a few days. Comments returns a post's top comments.

        - GET /v1/facebook/posts?page=NASA

        - GET /v1/facebook/posts?page=NASA&cursor=<next_cursor>

        Response time: 5–32 s typical, 60 s limit. Page fetch: Facebook loads a timeline a few posts at a time, so the page is fetched and its posts are paged in, ten to a request.

        Args:
            page: The Page's or profile's username, such as `NASA`, its numeric id, or a facebook.com link to it.
            newer_than: Only posts published at or after this date (`2026-11-01`, from midnight UTC) or time (`2026-11-01T09:00:00Z`). Pinned posts older than it are dropped too. Paging stops once a page reaches older ones (next_cursor is null), so a pull of what is new since your last run ends by itself. A call costs the same with it.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/facebook/posts', {'page': page, 'newer_than': newer_than, 'cursor': cursor})

    def comments(
        self,
        *,
        post: str,
    ) -> FacebookCommentsResponse:
        """Comments: `GET /v1/facebook/comments`

        post takes a link to a post or photo on a Page, a profile, or a public group: a /posts/ link as Posts returns it, a permalink.php or story.php link, or a photo link. A request returns the ten or so most relevant comments Facebook shows on the post page and no next_cursor; total_results is how many the post has. Replies are not read, only how many each comment has. Reels and videos are not supported. A post that does not exist, or is not public, returns 404.

        - GET /v1/facebook/comments?post=https://www.facebook.com/NASA/posts/pfbid02agzdfha1rfxszzJ1uK6TnN5oyL5wwNMNTrrUTyzj1aQZF9oZ2qfw3bLoHeJwhgw1l

        Response time: 1–8 s typical, 40 s limit. Page fetch.

        Args:
            post: A link to the post or photo, such as `https://www.facebook.com/NASA/posts/pfbid0…`. Posts returns it as results[].url.
        """
        return self.get('/v1/facebook/comments', {'post': post})

    def post(
        self,
        *,
        post: str,
    ) -> FacebookPostResponse:
        """Post Details: `GET /v1/facebook/post`

        post takes a link to a post or photo, as Posts returns it in results[].url. The post comes back shaped as a Posts result: its text, photos and video, reaction counts by type, comment and share counts, and its author. A post that does not exist, or is not public, returns 404 and is not charged. Its comments are the Comments endpoint.

        - GET /v1/facebook/post?post=https://www.facebook.com/NASA/posts/pfbid02agzdfha1rfxszzJ1uK6TnN5oyL5wwNMNTrrUTyzj1aQZF9oZ2qfw3bLoHeJwhgw1l

        Response time: 1–6 s typical, 60 s limit. Page fetch.

        Args:
            post: A link to the post or photo, such as `https://www.facebook.com/NASA/posts/pfbid0…`. Posts returns it as results[].url.
        """
        return self.get('/v1/facebook/post', {'post': post})

    def reels(
        self,
        *,
        page: str,
        cursor: str | None = None,
    ) -> FacebookReelsResponse:
        """Reels: `GET /v1/facebook/reels`

        One page of about ten reels from a page or profile, newest first: each reel's caption, date, duration, cover image, video file, and views, likes, comments, and shares where Facebook shows them. A page with no reels returns an empty list. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/facebook/reels?page=natgeo

        Response time: 2–10 s typical, 60 s limit. Page fetch.

        Args:
            page: A page or profile: a username such as `natgeo`, a numeric id, or a link to it.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/facebook/reels', {'page': page, 'cursor': cursor})

    def ads(
        self,
        *,
        query: str | None = None,
        page_id: str | None = None,
        country: str | None = None,
        active_status: str | None = None,
        media_type: str | None = None,
        ad_type: str | None = None,
        exact_phrase: bool | None = None,
        from_: str | None = None,
        to: str | None = None,
        cursor: str | None = None,
    ) -> FacebookAdsResponse:
        """Ads: `GET /v1/facebook/ads`

        Searches the Ad Library as its website does: query by keyword, page_id for one Page's ads (Facebook Pages returns a Page's page_id), or both. Each request returns about fifty ads; send next_cursor back as cursor for the next fifty. total_results is the Library's own count, which stops at 50,000 (50001 means more). Ads run on Facebook, Instagram, Messenger, Threads, and the Audience Network alike. ad_type=political searches political and issue ads, which carry who paid for them, spend, impressions, and reach; from and to keep the ads that ran in a date window.

        - GET /v1/facebook/ads?query=running%20shoes

        - GET /v1/facebook/ads?page_id=20409006880&active_status=all

        - GET /v1/facebook/ads?query=coffee&country=GB&media_type=video

        - GET /v1/facebook/ads?query=climate&ad_type=political&active_status=all&from=2026-11-01&to=2026-11-30

        Response time: 5–14 s typical, 60 s limit. Page fetch: The Ad Library shows thirty ads and loads the rest ten at a time, so the search is fetched and its ads are paged in, fifty to a request.

        Args:
            query: Keywords, as typed in the Library's search box. Give query, page_id, or both.
            page_id: A Page's numeric id, such as `20409006880`, for that Page's ads only. Facebook Pages returns it as page.page_id.
            country: Where the ads ran: an ISO 3166-1 alpha-2 code such as `US` or `GB`, or `ALL`. Default `US`.
            active_status: `active` (default), `inactive`, or `all`.
            media_type: `all` (default), `image`, `video`, `meme`, or `none`.
            ad_type: `all` (default), or `political` for political and issue ads, which carry paid_for_by, spend, impressions, and reach.
            exact_phrase: `true` to match query as an exact phrase. Default `false`, any of its words. Needs query.
            from_: Keep ads that ran on or after this day, `YYYY-MM-DD`, whenever they started.
            to: Keep ads that ran on or before this day, `YYYY-MM-DD`.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters. It grows as you page: a search goes about 800 ads deep.
        """
        return self.get('/v1/facebook/ads', {'query': query, 'page_id': page_id, 'country': country, 'active_status': active_status, 'media_type': media_type, 'ad_type': ad_type, 'exact_phrase': exact_phrase, 'from': from_, 'to': to, 'cursor': cursor})


class Glassdoor:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def jobs(
        self,
        *,
        q: str,
        location: str | None = None,
        workplace_type: str | None = None,
        job_type: str | None = None,
        posted: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> GlassdoorJobsResponse:
        """Jobs: `GET /v1/glassdoor/jobs`

        Public job cards only. job_type, workplace_type, pay band, and skills come from Glassdoor’s embedded listing data. location uses locKeyword, not Glassdoor’s IL/IC slug.

        - GET /v1/glassdoor/jobs?q=software+engineer

        - workplace_type=remote adds remoteWorkType=1. page is 1 to 10; next_cursor opens the next page.

        Response time: 1–7 s typical, 90 s limit. Page fetch.

        Args:
            q: Keyword Glassdoor searches over job titles.
            location: City or region. Mapped to Glassdoor's `locKeyword`.
            workplace_type: `remote`, `hybrid`, or `onsite`. `remote` adds Glassdoor’s remote filter.
            job_type: `full_time`, `part_time`, `contract`, `internship`, or `temporary`.
            posted: `1d`, `3d`, `7d`, or `14d`.
            page: Page to open, 1 to 10. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/glassdoor/jobs', {'q': q, 'location': location, 'workplace_type': workplace_type, 'job_type': job_type, 'posted': posted, 'page': page, 'cursor': cursor})

    def job(
        self,
        *,
        job_id: str,
    ) -> GlassdoorJobResponse:
        """Job Details: `GET /v1/glassdoor/job`

        job_id is the numeric listing id from a search result.

        - GET /v1/glassdoor/job?job_id=1010264063760

        Response time: 24–40 s typical, 70 s limit. Browser render: Glassdoor only shows a job inside a browser, and its job page is slow to load there.

        Args:
            job_id: Numeric Glassdoor job listing id, from a search result.
        """
        return self.get('/v1/glassdoor/job', {'job_id': job_id})

    def companies(
        self,
        *,
        q: str,
    ) -> GlassdoorCompaniesResponse:
        """Company Search: `GET /v1/glassdoor/companies`

        Returns employer_id and slug for Company and Salaries. The slug is case-sensitive; take it from here rather than guessing it.

        - GET /v1/glassdoor/companies?q=stripe

        Response time: 1–4 s typical, 70 s limit. Page fetch.

        Args:
            q: Company name, up to 100 characters.
        """
        return self.get('/v1/glassdoor/companies', {'q': q})

    def company(
        self,
        *,
        url: str | None = None,
        employer_id: str | None = None,
        slug: str | None = None,
    ) -> GlassdoorCompanyResponse:
        """Company Profiles: `GET /v1/glassdoor/company`

        Reads the employer’s public reviews page. latest_reviews holds the newest reviews the page shows (usually 3); older reviews are not returned.

        - GET /v1/glassdoor/company?employer_id=9079&slug=Google

        Response time: 13–36 s typical, 90 s limit. Page fetch: Glassdoor guards its company pages with a bot check, and getting a page past it takes about 35 seconds.

        Args:
            url: A link to the company on any Glassdoor page: Overview, Reviews, Salaries, Jobs, Interviews, or a review. Send it in place of `employer_id` and `slug`.
            employer_id: Numeric Glassdoor employer id from company search. Required with `slug` unless `url` is sent.
            slug: Case-sensitive company slug from company search. Required with `employer_id` unless `url` is sent.
        """
        return self.get('/v1/glassdoor/company', {'url': url, 'employer_id': employer_id, 'slug': slug})

    def salaries(
        self,
        *,
        url: str | None = None,
        employer_id: str | None = None,
        slug: str | None = None,
        location: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> GlassdoorSalariesResponse:
        """Salaries: `GET /v1/glassdoor/salaries`

        Base and total pay P10–P90 for each job title, in Glassdoor’s order (most reported first). 10 titles per page, up to page 20. Figures are Glassdoor’s estimates from reported salaries, for the employer’s home country unless location names one of the states or cities in locations[].

        - GET /v1/glassdoor/salaries?employer_id=9079&slug=Google&page=2

        - GET /v1/glassdoor/salaries?employer_id=9079&slug=Google&location=London

        - next_cursor opens the next page, and is null after page 20.

        Response time: 13–38 s typical, 90 s limit. Page fetch: Glassdoor guards its company pages with a bot check, and getting a page past it takes about 35 seconds.

        Args:
            url: A link to the company on any Glassdoor page: Overview, Reviews, Salaries, Jobs, Interviews, or a review. Send it in place of `employer_id` and `slug`.
            employer_id: Numeric Glassdoor employer id from company search. Required with `slug` unless `url` is sent.
            slug: Case-sensitive company slug from company search. Required with `employer_id` unless `url` is sent.
            location: A name or location_id from `locations[]`, such as `London` or `IS2280`. Omit for the employer's home country.
            page: Page to open, 1 to 20. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/glassdoor/salaries', {'url': url, 'employer_id': employer_id, 'slug': slug, 'location': location, 'page': page, 'cursor': cursor})


class GoogleAds:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def ads(
        self,
        *,
        advertiser_id: str | None = None,
        domain: str | None = None,
        region: str | None = None,
        format: str | None = None,
        from_: str | None = None,
        to: str | None = None,
        cursor: str | None = None,
    ) -> GoogleAdsAdsResponse:
        """Ads: `GET /v1/google-ads/ads`

        One page of 40 ads from the Ads Transparency Center, the newest shown first as the Center lists them. advertiser_id takes an id from Advertisers or a link to the advertiser in the Center; domain takes the site the ads lead to, and finds every advertiser that runs ads for it. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/google-ads/ads?advertiser_id=AR16735076323512287233

        - GET /v1/google-ads/ads?domain=nike.com&region=GB&format=video

        - from and to go together and reach back one year: the Center filters dates no further. An ad counts when it was shown at some point in the range.

        - total_results is the lower end of the Center's count, which it gives as a range (total_range).

        Response time: 1–3 s typical, 40 s limit. Page fetch.

        Args:
            advertiser_id: An advertiser id such as `AR16735076323512287233`, from Advertisers, or a link to the advertiser in the Center. Give it, `domain`, or both.
            domain: The site the ads lead to, such as `nike.com`; a link works too.
            region: Ads shown in one country, ISO 3166-1 alpha-2 such as `US`. Default anywhere.
            format: `text`, `image`, or `video`. Default all.
            from_: Ads shown on or after this day, `YYYY-MM-DD`, within the last year. Needs `to`.
            to: Ads shown on or before this day, `YYYY-MM-DD`, today at the latest. Needs `from`.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/google-ads/ads', {'advertiser_id': advertiser_id, 'domain': domain, 'region': region, 'format': format, 'from': from_, 'to': to, 'cursor': cursor})

    def advertisers(
        self,
        *,
        q: str,
    ) -> GoogleAdsAdvertisersResponse:
        """Advertisers: `GET /v1/google-ads/advertisers`

        Up to 50 advertisers whose verified name matches q, the ones with the most ads first, so the brand you mean comes before small advertisers with a similar name. Send an advertiser_id to Ads.

        - GET /v1/google-ads/advertisers?q=nike

        Response time: 1–3 s typical, 40 s limit. Page fetch.

        Args:
            q: An advertiser's name, or part of it.
        """
        return self.get('/v1/google-ads/advertisers', {'q': q})


class GoogleMaps:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def search(
        self,
        *,
        q: str,
        country: str | None = None,
        latitude: float | None = None,
        longitude: float | None = None,
        zoom: int | None = None,
        places: int | None = None,
    ) -> GoogleMapsSearchResponse:
        """Places: `GET /v1/google-maps/search`

        One Maps results list per request: 20 places, or up to 120 with places, the most Google lists for one search; Google ends some lists sooner. Repeats removed. Put the area in q, or pass latitude and longitude to search around a point. Phone and website come with most places, storefronts (cafés, restaurants, dentists) included; price, the week's hours, and reviews are on GET /v1/google-maps/place. For more than one list holds, Area Search (GET /v1/google-maps/area) searches a square as a grid of tiles.

        - GET /v1/google-maps/search?q=plumbers+in+Denver

        - GET /v1/google-maps/search?q=dentist&latitude=41.8781&longitude=-87.6298&zoom=15&places=120

        - No paging: one call returns the whole list, so there is no page or cursor and next_cursor is always null. places sets how many it loads.

        Response time: 1–5 s typical, 90 s limit. Page fetch: Maps' results list, 20 places a request, with the requests for more places sent at once. No browser.

        Args:
            q: What and where, as typed into Maps: `coffee in Austin TX`.
            country: ISO 3166-1 alpha-2 country the search is made from. Default `us`. Results are in English.
            latitude: Center the map here. Send with `longitude`.
            longitude: Center the map here. Send with `latitude`.
            zoom: Map zoom 3 to 21 when `latitude` is set. Default 14.
            places: How many places to load, 1 to 120, and the most returned. Fewer come back when Google ends the list sooner. Default 20.
        """
        return self.get('/v1/google-maps/search', {'q': q, 'country': country, 'latitude': latitude, 'longitude': longitude, 'zoom': zoom, 'places': places})

    def area(
        self,
        *,
        q: str,
        latitude: float,
        longitude: float,
        radius_km: float | None = None,
        country: str | None = None,
    ) -> GoogleMapsAreaResponse:
        """Area Search: `GET /v1/google-maps/area`

        Searches a square around latitude and longitude, radius_km to each side, as a grid of Maps searches, and returns each place inside the square once. The square is searched first; a part whose list was full is split into four and searched again closer in, twice at most, so a call searches 1 to 21 map tiles. A sparse area is one tile. Put only the category in q (dentist, not dentist in Chicago): a q that names a place searches that place from every tile. Phone and website come with most places. tiles says how many tiles were searched and how many did not load.

        - GET /v1/google-maps/area?q=dentist&latitude=41.8818&longitude=-87.6298&radius_km=3

        - One tile takes a few seconds; a dense square, up to 21 tiles in three rounds, takes longer.

        - Billed per map tile searched, 1 to 21; a tile that did not load is free.

        Response time: 2–20 s typical, 150 s limit. Page fetch: Each map tile is a Maps search for up to 120 places. A full tile is split into four and searched again, in up to three rounds.

        Args:
            q: The category, as typed into Maps, without a place name: `dentist`, `coffee`.
            latitude: The square's center. Send with `longitude`.
            longitude: The square's center. Send with `latitude`.
            radius_km: From the center to each side of the square, 0.5 to 20 km. Default 5: a 10 x 10 km square.
            country: ISO 3166-1 alpha-2 country the search is made from. Default `us`. Results are in English.
        """
        return self.get('/v1/google-maps/area', {'q': q, 'latitude': latitude, 'longitude': longitude, 'radius_km': radius_km, 'country': country})

    def place(
        self,
        *,
        place_id: str,
        country: str | None = None,
    ) -> GoogleMapsPlaceResponse:
        """Place Details: `GET /v1/google-maps/place`

        place_id comes from a search result or any Google Places source. place.view is full or limited: the limited view has no review count, histogram, or reviews. reviews are up to five Google shows first, with their full text, the minute they were posted, and the owner's reply. review_topics is usually empty.

        - GET /v1/google-maps/place?place_id=ChIJszGcvzV0bIcR3_6j5Gru8sM

        - Returns 404 not_found when Google Maps has no place with that id.

        Response time: 1–3 s typical, 60 s limit. Page fetch: Maps' own data for the place, its hours and reviews included, in one request. No browser.

        Args:
            place_id: Google place id, such as `ChIJszGcvzV0bIcR3_6j5Gru8sM`, from a search result or any Google Places source.
            country: ISO 3166-1 alpha-2 country the page is loaded from. Default `us`.
        """
        return self.get('/v1/google-maps/place', {'place_id': place_id, 'country': country})

    def contacts(
        self,
        *,
        q: str,
        location: str,
    ) -> GoogleMapsContactsResponse:
        """Leads: `GET /v1/google-maps/contacts`

        Searches Maps for q in location and returns up to 20 places, each with its listing (title, place_id, coordinates, rating, category, address, phone, website) and what its website publishes: emails, other phone numbers, and links to its Facebook, Instagram, LinkedIn, X, TikTok, and YouTube. A place whose website lists no email still comes, with emails empty.

        - GET /v1/google-maps/contacts?q=dentist&location=Denver, USA

        - Takes 5 to 15 s. A website that has not answered within 20 s comes back with empty emails, phones, and social.

        Response time: 5–15 s typical, 75 s limit. Page fetch.

        Args:
            q: What to search Maps for: `dentist`, `plumber`, `coffee`.
            location: Where, as text: a city and its country, such as `Denver, USA`.
        """
        return self.get('/v1/google-maps/contacts', {'q': q, 'location': location})


class Indeed:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def jobs(
        self,
        *,
        q: str,
        country: str | None = None,
        location: str | None = None,
        job_type: str | None = None,
        remote: bool | None = None,
        posted: str | None = None,
    ) -> IndeedJobsResponse:
        """Jobs: `GET /v1/indeed/jobs`

        q is required. country picks the Indeed site (15 countries; US by default). location maps to Indeed's l parameter. One page per search: narrow with location, job_type, remote, or posted. Job types and posted ages come in the site's own language.

        - GET /v1/indeed/jobs?q=software+engineer&location=United+States

        Response time: 1–3 s typical, 60 s limit. Page fetch.

        Args:
            q: Job title or keyword.
            country: The Indeed site to search, by ISO country code: `us` (default), `gb` (uk.indeed.com), `ca`, `au`, `in`, `de`, `fr`, `es`, `it`, `nl`, `ie`, `ch`, `sg`, `br`, or `jp`. Results and their links are that site's, in its language and currency.
            location: City, region, or country. Mapped to Indeed's `l`.
            job_type: `full_time`, `part_time`, `contract`, `internship`, or `temporary`.
            remote: `true` or `false`. Adds Indeed's remote filter.
            posted: `1d`, `3d`, `7d`, or `14d`.
        """
        return self.get('/v1/indeed/jobs', {'q': q, 'country': country, 'location': location, 'job_type': job_type, 'remote': remote, 'posted': posted})

    def job(
        self,
        *,
        job_id: str,
        country: str | None = None,
    ) -> IndeedJobResponse:
        """Job Details: `GET /v1/indeed/job`

        job_id is the job key from a search result. paragraphs holds the description; highlights are filled when it has headings for them. posted_at is the day the job was posted, null when Indeed says only "30+ days ago". valid_through is null, and company_logo and direct_apply are null when Indeed does not show them. An expired job returns 404 and is not charged.

        - GET /v1/indeed/job?job_id=e6489bd83820f079

        Response time: 1–2 s typical, 50 s limit. Page fetch.

        Args:
            job_id: 16-character hex Indeed job key, from a search result.
            country: The country of the search the job came from (`us` by default): a job opens only on its own country's Indeed site.
        """
        return self.get('/v1/indeed/job', {'job_id': job_id, 'country': country})

    def companies(
        self,
        *,
        q: str,
    ) -> IndeedCompaniesResponse:
        """Company Search: `GET /v1/indeed/companies`

        q is a company name. Each hit carries the company id the Company and Reviews endpoints take.

        - GET /v1/indeed/companies?q=blue+bottle

        Response time: 1–2 s typical, 50 s limit. Page fetch.

        Args:
            q: Company name.
        """
        return self.get('/v1/indeed/companies', {'q': q})

    def company(
        self,
        *,
        company: str,
    ) -> IndeedCompanyResponse:
        """Company Profiles: `GET /v1/indeed/company`

        company is a company id from Companies, or an indeed.com/cmp/ link such as a job result's company_url.

        - GET /v1/indeed/company?company=Google

        Response time: 1–2 s typical, 50 s limit. Page fetch.

        Args:
            company: Indeed company id such as `Google` or `Blue-Bottle-Coffee-db772533`, or an `indeed.com/cmp/` link.
        """
        return self.get('/v1/indeed/company', {'company': company})

    def reviews(
        self,
        *,
        company: str,
        sort_by: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> IndeedReviewsResponse:
        """Company Reviews: `GET /v1/indeed/reviews`

        company is a company id or an indeed.com/cmp/ link. Reviews come from every country, newest first unless sort_by says otherwise.

        - GET /v1/indeed/reviews?company=Google&sort_by=lowest_rating

        Response time: 1–2 s typical, 50 s limit. Page fetch.

        Args:
            company: Indeed company id such as `Google` or `Blue-Bottle-Coffee-db772533`, or an `indeed.com/cmp/` link.
            sort_by: `newest` (default), `highest_rating`, or `lowest_rating`.
            page: Page to open, 1 to 500. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/indeed/reviews', {'company': company, 'sort_by': sort_by, 'page': page, 'cursor': cursor})


class Instagram:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def post(
        self,
        *,
        shortcode: str,
    ) -> InstagramPostResponse:
        """Posts: `GET /v1/instagram/post`

        shortcode takes the code in a post's link, such as DeTUk4sDSp-, or the link itself: /p/, /reel/, and /tv/ links all work. A post that is gone, never existed, or is not public returns 404.

        - GET /v1/instagram/post?shortcode=DeTUk4sDSp-

        - GET /v1/instagram/post?shortcode=https://www.instagram.com/p/De-T1-ZiKeQ/

        Response time: 1–4 s typical, 40 s limit. Page fetch.

        Args:
            shortcode: The post's shortcode, such as `DeTUk4sDSp-`, or an instagram.com /p/, /reel/, or /tv/ link.
        """
        return self.get('/v1/instagram/post', {'shortcode': shortcode})

    def profile(
        self,
        *,
        username: str,
    ) -> InstagramProfileResponse:
        """Profiles: `GET /v1/instagram/profile`

        username takes a name, @name, or an instagram.com profile link. Follower and following counts are exact; the post count is as Instagram shows it, exact below 10,000 and rounded above (32K). An account that is gone or never existed returns 404.

        - GET /v1/instagram/profile?username=nasa

        - GET /v1/instagram/profile?username=@zachking

        Response time: 1–6 s typical, 40 s limit. Page fetch.

        Args:
            username: The username, such as `nasa` or `@nasa`, or an instagram.com profile link.
        """
        return self.get('/v1/instagram/profile', {'username': username})

    def hashtag(
        self,
        *,
        hashtag: str,
    ) -> InstagramHashtagResponse:
        """Hashtag Posts: `GET /v1/instagram/hashtag`

        hashtag takes a tag, #tag, or an instagram.com hashtag link. The response is the twelve popular reels Instagram shows for the tag, with play counts and authors; pass a shortcode to Post for likes, comments, and the date. Instagram has a public page for most tags but not all: brand names and rarely used tags often have none, and those return 404.

        - GET /v1/instagram/hashtag?hashtag=coffee

        - GET /v1/instagram/hashtag?hashtag=%23thirdwavecoffee

        Response time: 1–5 s typical, 40 s limit. Page fetch.

        Args:
            hashtag: The hashtag, such as `coffee` or `#coffee`, or an instagram.com /explore/tags/ link. Letters, digits, and underscores.
        """
        return self.get('/v1/instagram/hashtag', {'hashtag': hashtag})

    def posts(
        self,
        *,
        username: str,
        newer_than: str | None = None,
    ) -> InstagramPostsResponse:
        """Account Posts: `GET /v1/instagram/posts`

        username takes a name, @name, or an instagram.com profile link. Each post comes back as Post returns it: likes, comment count, caption, date, every photo and video, coauthors, tagged accounts, and its newest comments. Instagram's account page lists no more than the newest twelve posts, pinned posts first, so there is no next page. A post that fails to load is left out. An account that is gone or never existed returns 404; a private account returns its profile and no posts.

        - GET /v1/instagram/posts?username=nasa

        - GET /v1/instagram/posts?username=natgeo&newer_than=2026-11-01

        Response time: 5–18 s typical, 75 s limit. Page fetch: Instagram's profile page lists the posts without their counts, so the profile is fetched and then each post's page, all at once.

        Args:
            username: The username, such as `nasa` or `@nasa`, or an instagram.com profile link.
            newer_than: Only posts published at or after this date (`2026-11-01`, from midnight UTC) or time (`2026-11-01T09:00:00Z`). Posts uploaded more than a day before it are not loaded. A call costs the same with it.
        """
        return self.get('/v1/instagram/posts', {'username': username, 'newer_than': newer_than})

    def reels(
        self,
        *,
        username: str,
        newer_than: str | None = None,
    ) -> InstagramReelsResponse:
        """Account Reels: `GET /v1/instagram/reels`

        username takes a name, @name, or an instagram.com profile link. The response is the twelve newest reels on the account's reels tab, each with its play, like, and comment counts, from one page. The tab carries no captions: pass a shortcode to Post for the caption and comments, or use Account Posts. Instagram's reels tab lists no more than twelve reels, so there is no next page. An account that is gone or never existed returns 404; a private account returns no reels.

        - GET /v1/instagram/reels?username=nasa

        - GET /v1/instagram/reels?username=@zachking&newer_than=2026-11-01

        Response time: 1–4 s typical, 40 s limit. Page fetch.

        Args:
            username: The username, such as `nasa` or `@nasa`, or an instagram.com profile link.
            newer_than: Only reels created at or after this date (`2026-11-01`, from midnight UTC) or time (`2026-11-01T09:00:00Z`). It compares created_at, when the reel was uploaded, which for a scheduled reel is before it went out. A call costs the same with it.
        """
        return self.get('/v1/instagram/reels', {'username': username, 'newer_than': newer_than})

    def comments(
        self,
        *,
        shortcode: str,
        cursor: str | None = None,
    ) -> InstagramCommentsResponse:
        """Comments: `GET /v1/instagram/comments`

        One page of about 15 to 25 comments on a post or reel, with each comment's author, likes, and, when Instagram shows it, how many replies it has. A post with no comments returns an empty list. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/instagram/comments?shortcode=DeTUk4sDSp-

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            shortcode: A post or reel's shortcode, such as `DeTUk4sDSp-`, or its link.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/instagram/comments', {'shortcode': shortcode, 'cursor': cursor})

    def tagged(
        self,
        *,
        username: str,
        cursor: str | None = None,
    ) -> InstagramTaggedResponse:
        """Tagged Posts: `GET /v1/instagram/tagged`

        One page of about 20 posts in which other accounts tagged this one, newest first: who posted each, its caption, counts, location, and every account tagged. The listing carries no images, so cover is null. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/instagram/tagged?username=nasa

        Response time: 2–8 s typical, 60 s limit. Page fetch.

        Args:
            username: A username such as `nasa` or `@nasa`, or a link to the profile.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/instagram/tagged', {'username': username, 'cursor': cursor})

    def search(
        self,
        *,
        q: str,
        cursor: str | None = None,
    ) -> InstagramSearchResponse:
        """Reels Search: `GET /v1/instagram/search`

        One page of about 20 reels matching q, as Instagram's search ranks them: each reel's caption, cover, video file, plays, likes, comments, length, location, and author. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/instagram/search?q=espresso

        Response time: 6–15 s typical, 60 s limit. Page fetch.

        Args:
            q: A keyword or phrase.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/instagram/search', {'q': q, 'cursor': cursor})

    def contact(
        self,
        *,
        username: str,
    ) -> InstagramContactResponse:
        """Contacts: `GET /v1/instagram/contact`

        username takes a name, @name, or an instagram.com profile link. contact holds the account's emails (its contact button first, then any in its bio), phone numbers, website, bio links, and whether it is a business account. An account that shows no email or phone returns contact: null, and that request is free. An account that is gone or never existed returns 404.

        - GET /v1/instagram/contact?username=bluebottle

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            username: The username, such as `bluebottle` or `@bluebottle`, or an instagram.com profile link.
        """
        return self.get('/v1/instagram/contact', {'username': username})


class Linkedin:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def profile(
        self,
        *,
        profile: str,
    ) -> LinkedinProfileResponse:
        """Profiles: `GET /v1/linkedin/profile`

        One profile: name, headline, about, location, photo, follower and connection counts, and the badges LinkedIn shows, with every role in experience[] (a current role has end_date null), education[], skills, certifications, and languages. Skills, certifications, the badges and profile_id are often empty or null: LinkedIn does not show them on every profile. Dates are as LinkedIn prints them, such as `Feb 2014` or `2000`. A profile that does not exist returns 404 and is not charged.

        - GET /v1/linkedin/profile?profile=satyanadella

        - GET /v1/linkedin/profile?profile=https://www.linkedin.com/in/williamhgates/

        Response time: 1–6 s typical, 60 s limit. Page fetch.

        Args:
            profile: A profile URL such as `https://www.linkedin.com/in/satyanadella/`, or the id in it, `satyanadella`.
        """
        return self.get('/v1/linkedin/profile', {'profile': profile})

    def company(
        self,
        *,
        company: str,
    ) -> LinkedinCompanyResponse:
        """Companies: `GET /v1/linkedin/company`

        One company page: name, tagline, description, website, industry, company type, the number of members who list it as their employer and the size band it states, followers, founding year, specialities, every address with the headquarters marked, and logo. verified and funding, from Crunchbase, are often null. company_id is the id Job Search filters by.

        - GET /v1/linkedin/company?company=stripe

        - GET /v1/linkedin/company?company=https://www.linkedin.com/company/microsoft/

        Response time: 1–6 s typical, 60 s limit. Page fetch.

        Args:
            company: A company page URL such as `https://www.linkedin.com/company/stripe/`, or the name in it, `stripe`.
        """
        return self.get('/v1/linkedin/company', {'company': company})

    def job(
        self,
        *,
        job_id: str,
    ) -> LinkedinJobResponse:
        """Job Details: `GET /v1/linkedin/job`

        One posting: title, full description, the hiring company with its logo and LinkedIn page, location, employment type, seniority, industries, applicants, the day it was posted, and whether it still takes applications. Salary, the employer's own application page, expiry, views, benefits, the hiring team, the company's size and website, and the location split into city, state, and country are usually null.

        - GET /v1/linkedin/job?job_id=4476882191

        - GET /v1/linkedin/job?job_id=https://www.linkedin.com/jobs/view/4476882191/

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            job_id: A job id such as `4476882191`, from Job Search, or a LinkedIn job URL.
        """
        return self.get('/v1/linkedin/job', {'job_id': job_id})

    def jobs(
        self,
        *,
        q: str,
        location: str | None = None,
        posted: str | None = None,
        employment_type: str | None = None,
        experience_level: str | None = None,
        workplace: str | None = None,
        company_id: str | None = None,
        cursor: str | None = None,
    ) -> LinkedinJobsResponse:
        """Job Search: `GET /v1/linkedin/jobs`

        One page of 10 jobs, as LinkedIn ranks them, with title, company, location, and posting date. Filter by when it was posted, employment type, seniority, remote, hybrid or on-site, and a company's id from Companies. next_cursor, sent back as cursor, opens the next page. Job Details has the full posting.

        - GET /v1/linkedin/jobs?q=data+engineer&location=United+States

        - GET /v1/linkedin/jobs?q=nurse&location=Texas&posted=24h&employment_type=full-time

        - GET /v1/linkedin/jobs?q=engineer&company_id=2135371&workplace=remote

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            q: A job title or keywords.
            location: A city, region, or country, such as `Berlin` or `United States`. Default anywhere.
            posted: Posted within the last `24h`, `week`, or `month`. Default any time.
            employment_type: `full-time`, `part-time`, `contract`, `internship`, or `temporary`.
            experience_level: `internship`, `entry`, `associate`, `mid-senior`, `director`, or `executive`.
            workplace: `remote`, `hybrid`, or `onsite`.
            company_id: Jobs at one company: its numeric id, `company.company_id` from Companies.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/linkedin/jobs', {'q': q, 'location': location, 'posted': posted, 'employment_type': employment_type, 'experience_level': experience_level, 'workplace': workplace, 'company_id': company_id, 'cursor': cursor})

    def posts(
        self,
        *,
        q: str,
        posted: str | None = None,
        cursor: str | None = None,
    ) -> LinkedinPostsResponse:
        """Post Search: `GET /v1/linkedin/posts`

        One page of ten posts matching q, newest first, each with its author, text, reaction and comment counts. posted narrows them to the last hour, day, week, month, or year. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/linkedin/posts?q=data+engineering

        - GET /v1/linkedin/posts?q=hiring+rust&posted=week

        Response time: 3–18 s typical, 60 s limit. Page fetch.

        Args:
            q: What to search for.
            posted: `hour`, `day`, `week`, `month`, or `year`: posts from that window only.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/linkedin/posts', {'q': q, 'posted': posted, 'cursor': cursor})

    def company_posts(
        self,
        *,
        company: str,
        cursor: str | None = None,
    ) -> LinkedinCompanyPostsResponse:
        """Company Posts: `GET /v1/linkedin/company-posts`

        A company page's posts, newest first, ten a page, with each post's text, date, author, and reaction and comment counts. Reposts name the original author. Pages after the first leave reaction and comment counts null. A company page that does not exist returns 404 and is not charged. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/linkedin/company-posts?company=stripe

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            company: A company page URL such as `https://www.linkedin.com/company/stripe/`, or the name in it.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/linkedin/company-posts', {'company': company, 'cursor': cursor})


class Reddit:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def search(
        self,
        *,
        q: str,
        subreddit: str | None = None,
        sort: str | None = None,
        time: str | None = None,
        cursor: str | None = None,
    ) -> RedditSearchResponse:
        """Search: `GET /v1/reddit/search`

        One page of posts matching q, searched as you wrote it (Reddit's spelling correction is off): about 7 across all of Reddit, 25 or more within a subreddit. sort and time order and narrow them as Reddit's own search does. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/reddit/search?q=espresso+machine

        - GET /v1/reddit/search?q=crm&sort=top&time=year

        - GET /v1/reddit/search?q=grinder&subreddit=espresso

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            q: What to search for.
            subreddit: Search one subreddit only: a name such as `espresso`, `r/espresso`, or its link.
            sort: `relevance`, `hot`, `top`, `new`, or `comments`. Default relevance.
            time: `hour`, `day`, `week`, `month`, `year`, or `all`. Default all.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/reddit/search', {'q': q, 'subreddit': subreddit, 'sort': sort, 'time': time, 'cursor': cursor})

    def subreddit(
        self,
        *,
        subreddit: str,
        sort: str | None = None,
        time: str | None = None,
        cursor: str | None = None,
    ) -> RedditSubredditResponse:
        """Subreddit Posts: `GET /v1/reddit/subreddit`

        One page of about 25 posts from a subreddit, in the order you pick. With sort=top, time sets the window (today by default). A subreddit that does not exist returns 404 and is not charged. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/reddit/subreddit?subreddit=espresso

        - GET /v1/reddit/subreddit?subreddit=r/programming&sort=top&time=week

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            subreddit: A name such as `espresso`, `r/espresso`, or the subreddit's link.
            sort: `hot`, `new`, or `top`. Default hot.
            time: With `sort=top` only: `hour`, `day`, `week`, `month`, `year`, or `all`. Default day.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/reddit/subreddit', {'subreddit': subreddit, 'sort': sort, 'time': time, 'cursor': cursor})

    def post(
        self,
        *,
        post: str,
    ) -> RedditPostResponse:
        """Posts: `GET /v1/reddit/post`

        One post by its id or link, with when it was posted and edited, its score and upvote ratio, its text or the link it points to, its preview image, and whether it is NSFW, locked, or archived. Its comments are the Comments endpoint.

        - GET /v1/reddit/post?post=z1c9z

        - GET /v1/reddit/post?post=https://www.reddit.com/r/IAmA/comments/z1c9z/

        Response time: 1–4 s typical, 60 s limit. Page fetch.

        Args:
            post: A post id such as `z1c9z`, or the post's link (reddit.com, old.reddit.com, or redd.it).
        """
        return self.get('/v1/reddit/post', {'post': post})

    def comments(
        self,
        *,
        post: str,
        cursor: str | None = None,
    ) -> RedditCommentsResponse:
        """Comments: `GET /v1/reddit/comments`

        One page of comments in thread order, as Reddit shows them: 25 on the first page, up to about 100 on each later one, each top-level comment followed by its replies. Replies Reddit folds under "more replies" are left out. parent_id names the comment a reply answers, null for a reply to the post, so the tree can be rebuilt. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/reddit/comments?post=z1c9z

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            post: A post id such as `z1c9z`, or the post's link.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/reddit/comments', {'post': post, 'cursor': cursor})


class Reuters:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def search(
        self,
        *,
        section: str | None = None,
        author: str | None = None,
    ) -> ReutersSearchResponse:
        """Headlines: `GET /v1/reuters/search`

        section is a path such as world or business/finance. author is a reuters.com/authors/ slug. Send one, not both. A listing is one page, so there is no page or cursor.

        - GET /v1/reuters/search

        - GET /v1/reuters/search?section=business/finance

        - GET /v1/reuters/search?author=gram-slattery

        Response time: 1–2 s typical, 50 s limit. Page fetch.

        Args:
            section: Path under reuters.com: `world` (default), `business`, `business/finance`, `markets`, `technology`, `sports`, … Mutually exclusive with `author`.
            author: `reuters.com/authors/` slug. Mutually exclusive with `section`.
        """
        return self.get('/v1/reuters/search', {'section': section, 'author': author})

    def article(
        self,
        *,
        url: str,
    ) -> ReutersArticleResponse:
        """Articles: `GET /v1/reuters/article`

        url must be a reuters.com story link, usually taken from a listing.

        - GET /v1/reuters/article?url=

        - Read article.paragraphs, access, tags, and image.

        Response time: 1–3 s typical, 50 s limit. Page fetch.

        Args:
            url: Article URL, usually a `url` from a search result on this API.
        """
        return self.get('/v1/reuters/article', {'url': url})


class Tiktok:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def video(
        self,
        *,
        video_id: str,
    ) -> TiktokVideoResponse:
        """Videos: `GET /v1/tiktok/video`

        video_id takes the post id or a tiktok.com/@user/video/ or /photo/ link. Share links (vm.tiktok.com, tiktok.com/t/) hide the id: open one and pass the address it lands on. Counts are as the post page shows them, which rounds large numbers (35,200 likes). A post that is gone or never existed returns 404.

        - GET /v1/tiktok/video?video_id=6718335390845095173

        - GET /v1/tiktok/video?video_id=https://www.tiktok.com/@nasa/photo/7666116075708239117

        Response time: 1–4 s typical, 40 s limit. Page fetch.

        Args:
            video_id: The post id, such as `6718335390845095173`, or a tiktok.com/@user/video/ or /photo/ link.
        """
        return self.get('/v1/tiktok/video', {'video_id': video_id})

    def profile(
        self,
        *,
        username: str,
    ) -> TiktokProfileResponse:
        """Profiles: `GET /v1/tiktok/profile`

        username takes a name, @name, or a tiktok.com/@name link. Counts are exact. The account’s posts are the Videos endpoint. An account that is gone, banned, or never existed returns 404.

        - GET /v1/tiktok/profile?username=nasa

        - GET /v1/tiktok/profile?username=@duolingo

        Response time: 1–7 s typical, 40 s limit. Page fetch.

        Args:
            username: The username, such as `nasa` or `@nasa`, or a tiktok.com/@name link.
        """
        return self.get('/v1/tiktok/profile', {'username': username})

    def videos(
        self,
        *,
        username: str,
        newer_than: str | None = None,
    ) -> TiktokVideosResponse:
        """Profile Videos: `GET /v1/tiktok/videos`

        username takes a name, @name, or a tiktok.com/@name link. One request returns the account’s posts, newest first: all of a small account’s, about the 100 most recent of a large one. A pinned post stands at its own date. It takes 10 to 25 seconds, because the posts are read a few at a time; newer_than with a recent date makes it faster. There is no next page. A private account returns its profile and no posts.

        - GET /v1/tiktok/videos?username=nasa

        - GET /v1/tiktok/videos?username=https://www.tiktok.com/@duolingo

        Response time: 10–25 s typical, 60 s limit. Page fetch: TikTok lists an account's posts fifteen at a time, so up to seven pages of them are read one after another.

        Args:
            username: The username, such as `nasa` or `@nasa`, or a tiktok.com/@name link.
            newer_than: Only posts published at or after this date (`2026-11-01`, from midnight UTC) or time (`2026-11-01T09:00:00Z`). The more recent it is, the faster the answer. A call costs the same with it.
        """
        return self.get('/v1/tiktok/videos', {'username': username, 'newer_than': newer_than})

    def hashtag(
        self,
        *,
        hashtag: str,
    ) -> TiktokHashtagResponse:
        """Hashtag Videos: `GET /v1/tiktok/hashtag`

        hashtag takes a name, #name, or a tiktok.com/tag/ link. One request returns the posts TikTok shows on the hashtag page: about 100 to 120, in TikTok’s own order, which favours popular posts. It takes 5 to 15 seconds. There is no next page. A hashtag nobody has used returns 404.

        - GET /v1/tiktok/hashtag?hashtag=espresso

        - GET /v1/tiktok/hashtag?hashtag=%23booktok

        Response time: 4–15 s typical, 60 s limit. Page fetch: The hashtag's counts are read first, then four pages of its posts at once.

        Args:
            hashtag: The hashtag’s name, such as `espresso` or `#espresso`, or a tiktok.com/tag/ link.
        """
        return self.get('/v1/tiktok/hashtag', {'hashtag': hashtag})

    def search(
        self,
        *,
        q: str,
        sort: str | None = None,
        cursor: str | None = None,
    ) -> TiktokSearchResponse:
        """Search: `GET /v1/tiktok/search`

        One page of 20 to 30 videos matching q, by relevance, most liked, or newest. Each video is shaped as a Video result: its description, counts, cover, sound, and author. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/tiktok/search?q=espresso

        - GET /v1/tiktok/search?q=espresso&sort=date

        Response time: 1–6 s typical, 60 s limit. Page fetch.

        Args:
            q: A keyword or phrase.
            sort: `relevance`, `likes`, or `date`. Default relevance.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/tiktok/search', {'q': q, 'sort': sort, 'cursor': cursor})

    def comments(
        self,
        *,
        video_id: str,
        cursor: str | None = None,
    ) -> TiktokCommentsResponse:
        """Comments: `GET /v1/tiktok/comments`

        One page of about 50 comments on a video, with each comment's author, likes, and how many replies it has. A video with no comments returns an empty list. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/tiktok/comments?video_id=6718335390845095173

        Response time: 1–8 s typical, 60 s limit. Page fetch.

        Args:
            video_id: A post id such as `6718335390845095173`, or a link to the post.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/tiktok/comments', {'video_id': video_id, 'cursor': cursor})


class Trustpilot:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def reviews(
        self,
        *,
        domain: str,
        stars: str | None = None,
        language: str | None = None,
        sort: str | None = None,
        date: str | None = None,
        verified: bool | None = None,
        replies: bool | None = None,
        q: str | None = None,
        topic: str | None = None,
        newer_than: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> TrustpilotReviewsResponse:
        """Reviews: `GET /v1/trustpilot/reviews`

        Public Trustpilot profile only. Anonymous listings stop at page 10. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/trustpilot/reviews?domain=stripe.com

        - GET /v1/trustpilot/reviews?domain=stripe.com&stars=1,2&language=all&sort=recency

        - Anonymous review lists stop at page 10. Pass language=all for every language Trustpilot lists.

        Response time: 7–30 s typical, 45 s limit. Browser render: Trustpilot blocks plain requests, so a browser opens the first page; the pages after it come in a second or two.

        Args:
            domain: Public hostname, with or without `https://`. IPs and localhost are rejected.
            stars: Star filter, 1 through 5. Accepts `5`, `1,2`, or repeated `stars=1&stars=2`.
            language: ISO 639-1/3 code, or `all`. `.com` defaults to English unless `all` is set.
            sort: `recency` (Trustpilot default) or `relevance`.
            date: `last30days`, `last3months`, `last6months`, or `last12months`.
            verified: `true` to keep verified reviews only.
            replies: `true` to keep reviews with a company reply.
            q: Keyword to search the reviews for (Trustpilot's `search=`).
            topic: Trustpilot topic id, e.g. `customer_service`.
            newer_than: Only reviews published at or after this date (`2026-11-01`, from midnight UTC) or time (`2026-11-01T09:00:00Z`). Paging stops once a page reaches older ones (next_cursor is null), unless sort=relevance, which is not by date. A call costs the same with it.
            page: Page to open, 1 to 10. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/trustpilot/reviews', {'domain': domain, 'stars': stars, 'language': language, 'sort': sort, 'date': date, 'verified': verified, 'replies': replies, 'q': q, 'topic': topic, 'newer_than': newer_than, 'page': page, 'cursor': cursor})

    def search(
        self,
        *,
        q: str,
        claimed: bool | None = None,
        min_trust_score: float | str | None = None,
        min_reviews: float | str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> TrustpilotSearchResponse:
        """Business Search: `GET /v1/trustpilot/search`

        One Trustpilot search page per call. Search country is echoed and does not filter.

        - GET /v1/trustpilot/search?q=bank&claimed=true&min_trust_score=4.0

        Response time: 7–30 s typical, 45 s limit. Browser render: Trustpilot blocks plain requests, so a browser opens the page.

        Args:
            q: Business name or domain fragment Trustpilot search accepts.
            claimed: `true` to keep claimed profiles.
            min_trust_score: `3.0`, `4.0`, or `4.5`. A bare `4` becomes `4.0`.
            min_reviews: `100`, `250`, or `500`. Other values are ignored by Trustpilot.
            page: Page to open, 1 to 100. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/trustpilot/search', {'q': q, 'claimed': claimed, 'min_trust_score': min_trust_score, 'min_reviews': min_reviews, 'page': page, 'cursor': cursor})

    def categories(
        self,
        *,
        category: str,
        country: str | None = None,
        sort: str | None = None,
        claimed: bool | None = None,
        min_trust_score: float | str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> TrustpilotCategoriesResponse:
        """Category Rankings: `GET /v1/trustpilot/categories`

        Category country filters. Trustpilot caps the listing around 10,000 hits.

        - GET /v1/trustpilot/categories?category=bank&country=GB&claimed=true&sort=latest_review

        Response time: 7–30 s typical, 45 s limit. Browser render: Trustpilot blocks plain requests, so a browser opens the page.

        Args:
            category: Trustpilot category id, e.g. `bank`.
            country: ISO-2. `UK` is accepted as `GB`.
            sort: `recommended` (default), `latest_review`, or `reviews_count`.
            claimed: `true` to keep claimed profiles.
            min_trust_score: `3.0`, `4.0`, or `4.5`.
            page: Page to open, 1 to 500. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/trustpilot/categories', {'category': category, 'country': country, 'sort': sort, 'claimed': claimed, 'min_trust_score': min_trust_score, 'page': page, 'cursor': cursor})


class Twitter:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def search(
        self,
        *,
        q: str,
        sort: str | None = None,
        media: str | None = None,
        cursor: str | None = None,
    ) -> TwitterSearchResponse:
        """Search: `GET /v1/twitter/search`

        One page of about 20 posts matching q. q takes X's own search operators (from:NASA, lang:en, since:2026-01-01, -filter:replies). sort picks latest or top; media keeps photos or videos only. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/twitter/search?q=espresso

        - GET /v1/twitter/search?q=from:NASA%20moon&sort=top

        Response time: 2–20 s typical, 60 s limit. Page fetch.

        Args:
            q: What to search for; X's search operators work.
            sort: `latest` or `top`. Default latest.
            media: `photos` or `videos`: posts with that media only.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/twitter/search', {'q': q, 'sort': sort, 'media': media, 'cursor': cursor})

    def profile(
        self,
        *,
        username: str,
    ) -> TwitterProfileResponse:
        """Profiles: `GET /v1/twitter/profile`

        One account by its username or link: its name, bio, location, website, pictures, join date, follower, following, post, and media counts, whether it is verified or private, and its pinned posts.

        - GET /v1/twitter/profile?username=NASA

        Response time: 1–3 s typical, 60 s limit. Page fetch.

        Args:
            username: A username such as `NASA`, `@NASA`, or a link to the account.
        """
        return self.get('/v1/twitter/profile', {'username': username})

    def posts(
        self,
        *,
        username: str,
        replies: bool | None = None,
        cursor: str | None = None,
    ) -> TwitterPostsResponse:
        """Account Posts: `GET /v1/twitter/posts`

        One page of about 20 of an account's posts, newest first, pinned posts marked. replies=true adds its replies to others, as its Replies tab shows them. A protected account returns an empty list. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/twitter/posts?username=NASA

        - GET /v1/twitter/posts?username=NASA&replies=true

        Response time: 1–4 s typical, 60 s limit. Page fetch.

        Args:
            username: A username such as `NASA`, `@NASA`, or a link to the account.
            replies: `true` to include its replies to others. Default false.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/twitter/posts', {'username': username, 'replies': replies, 'cursor': cursor})

    def post(
        self,
        *,
        post: str,
    ) -> TwitterPostResponse:
        """Posts: `GET /v1/twitter/post`

        One post by its id or link, with its author, text, language, photos and video files, and every count X shows. Its replies are the Replies endpoint.

        - GET /v1/twitter/post?post=2129651839171780983

        - GET /v1/twitter/post?post=https://x.com/NASA/status/2129651839171780983

        Response time: 1–3 s typical, 60 s limit. Page fetch.

        Args:
            post: A post id such as `2129651839171780983`, or the post's link (x.com or twitter.com).
        """
        return self.get('/v1/twitter/post', {'post': post})

    def replies(
        self,
        *,
        post: str,
        cursor: str | None = None,
    ) -> TwitterRepliesResponse:
        """Replies: `GET /v1/twitter/replies`

        One page of 20 to 40 replies to a post, in the order X shows them, each a post of its own with its author and counts. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/twitter/replies?post=2129651839171780983

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            post: A post id such as `2129651839171780983`, or the post's link (x.com or twitter.com).
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/twitter/replies', {'post': post, 'cursor': cursor})

    def followers(
        self,
        *,
        username: str,
        cursor: str | None = None,
    ) -> TwitterFollowersResponse:
        """Followers: `GET /v1/twitter/followers`

        One page of about 70 accounts following this one, most recent followers first, each with its bio, location, and counts. A protected account returns an empty list. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/twitter/followers?username=NASA

        Response time: 1–6 s typical, 60 s limit. Page fetch.

        Args:
            username: A username such as `NASA`, `@NASA`, or a link to the account.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/twitter/followers', {'username': username, 'cursor': cursor})

    def following(
        self,
        *,
        username: str,
        cursor: str | None = None,
    ) -> TwitterFollowingResponse:
        """Following: `GET /v1/twitter/following`

        One page of about 70 accounts this one follows, most recently followed first, each with its bio, location, and counts. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/twitter/following?username=NASA

        Response time: 1–6 s typical, 60 s limit. Page fetch.

        Args:
            username: A username such as `NASA`, `@NASA`, or a link to the account.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/twitter/following', {'username': username, 'cursor': cursor})

    def users(
        self,
        *,
        q: str,
        cursor: str | None = None,
    ) -> TwitterUsersResponse:
        """Account Search: `GET /v1/twitter/users`

        One page of about 20 accounts matching q, as X's People search ranks them. Counts are null where X's search does not show them; Profiles has them all. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/twitter/users?q=nasa

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            q: A name or keyword.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/twitter/users', {'q': q, 'cursor': cursor})


class Youtube:
    def __init__(self, get: Callable[..., Any]) -> None:
        self.get = get

    def search(
        self,
        *,
        q: str,
        type: str | None = None,
        sort_by: str | None = None,
        upload_date: str | None = None,
        duration: str | None = None,
        cursor: str | None = None,
    ) -> YoutubeSearchResponse:
        """Video Search: `GET /v1/youtube/search`

        One page of YouTube search results, about 20 at a time, with the filters of YouTube’s own filter menu. type picks videos (the default), channels, playlists, or all, which mixes them as YouTube’s own results page does. sort_by orders by relevance or popularity; upload_date and duration narrow the videos. next_cursor, sent back as cursor, opens the next page with the same filters.

        - GET /v1/youtube/search?q=python+tutorial

        - GET /v1/youtube/search?q=espresso&type=channel

        - GET /v1/youtube/search?q=crm+tutorial&upload_date=week&duration=long&sort_by=popularity

        - YouTube no longer sorts by upload date or rating, so neither is offered. For the newest videos, set upload_date to today or week.

        Response time: 1–6 s typical, 40 s limit. Page fetch.

        Args:
            q: The search, as typed into YouTube.
            type: `video`, `channel`, `playlist`, or `all`. Default `video`.
            sort_by: `relevance` (the default) or `popularity`, most viewed first.
            upload_date: Only videos uploaded `today`, this `week`, this `month`, or this `year`. Needs type `video` or `all`.
            duration: `short` (under 3 minutes), `medium` (3 to 20 minutes), or `long` (over 20 minutes). Needs type `video` or `all`.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/youtube/search', {'q': q, 'type': type, 'sort_by': sort_by, 'upload_date': upload_date, 'duration': duration, 'cursor': cursor})

    def video(
        self,
        *,
        video_id: str,
    ) -> YoutubeVideoResponse:
        """Video Details: `GET /v1/youtube/video`

        A public video’s title, description, length, views, likes, publish time, category, keywords, and channel with its subscriber count. video_id takes an id or any YouTube link to the video.

        - GET /v1/youtube/video?video_id=aircAruvnKk

        Response time: 1–4 s typical, 40 s limit. Page fetch.

        Args:
            video_id: The 11-character id, such as `dQw4w9WgXcQ`, or a watch, shorts, embed, live, or youtu.be link.
        """
        return self.get('/v1/youtube/video', {'video_id': video_id})

    def channel(
        self,
        *,
        channel: str,
        newer_than: str | None = None,
        cursor: str | None = None,
    ) -> YoutubeChannelResponse:
        """Channel Videos: `GET /v1/youtube/channel`

        The channel’s name, handle, description, subscribers, and video count, with its videos 30 at a time, newest first. channel takes an @handle, a channel id starting with UC, or a link to the channel. next_cursor opens the next 30 videos; a continued page carries videos only, with channel null.

        - GET /v1/youtube/channel?channel=@3blue1brown

        - GET /v1/youtube/channel?channel=UCYO_jab_esuFRV4b17AJtAw

        Response time: 1–4 s typical, 40 s limit. Page fetch.

        Args:
            channel: An @handle such as `@nasa`, a channel id starting with `UC`, or a link to the channel.
            newer_than: Only videos published at or after this date (`2026-11-01`, from midnight UTC) or time (`2026-11-01T09:00:00Z`). published_at is counted back from the age YouTube prints ("3 weeks ago"), so the cut is as fine as published_precision. Paging stops once a page reaches older ones (next_cursor is null), so a pull of what is new since your last run ends by itself. A call costs the same with it.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/youtube/channel', {'channel': channel, 'newer_than': newer_than, 'cursor': cursor})

    def comments(
        self,
        *,
        video_id: str,
        sort_by: str | None = None,
        cursor: str | None = None,
    ) -> YoutubeCommentsResponse:
        """Comments: `GET /v1/youtube/comments`

        Top-level comments on a public video, 20 at a time, by YouTube’s top order or newest first. Each carries its text, likes, reply count, and author. next_cursor opens the next 20. A video with comments turned off returns 404.

        - GET /v1/youtube/comments?video_id=aircAruvnKk

        - GET /v1/youtube/comments?video_id=aircAruvnKk&sort_by=newest

        Response time: 1–15 s typical, 40 s limit. Page fetch.

        Args:
            video_id: The 11-character id, such as `dQw4w9WgXcQ`, or a watch, shorts, embed, live, or youtu.be link.
            sort_by: `top` or `newest`. Default `top`.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/youtube/comments', {'video_id': video_id, 'sort_by': sort_by, 'cursor': cursor})

    def transcript(
        self,
        *,
        video_id: str,
        language: str | None = None,
    ) -> YoutubeTranscriptResponse:
        """Transcripts: `GET /v1/youtube/transcript`

        video_id takes an 11-character id or any watch, shorts, embed, live, or youtu.be link. Without language, English is returned when the video has it, else its first uploaded track. A language such as pt matches a regional track such as pt-BR.

        - GET /v1/youtube/transcript?video_id=jNQXAC9IVRw

        - GET /v1/youtube/transcript?video_id=https://youtu.be/aircAruvnKk&language=es

        Response time: 1–10 s typical, 50 s limit. Page fetch.

        Args:
            video_id: The 11-character id, such as `dQw4w9WgXcQ`, or a watch, shorts, embed, live, or youtu.be link.
            language: Caption language code, such as `en`, `de`, or `pt-BR`. `pt` also matches `pt-BR`. Default: English, else the first uploaded track.
        """
        return self.get('/v1/youtube/transcript', {'video_id': video_id, 'language': language})


class Endpoints:
    """One method per endpoint, named after its path."""

    def __init__(self) -> None:
        self.amazon = Amazon(self.get)
        self.ap = Ap(self.get)
        self.bloomberg = Bloomberg(self.get)
        self.facebook = Facebook(self.get)
        self.glassdoor = Glassdoor(self.get)
        self.google_ads = GoogleAds(self.get)
        self.google_maps = GoogleMaps(self.get)
        self.indeed = Indeed(self.get)
        self.instagram = Instagram(self.get)
        self.linkedin = Linkedin(self.get)
        self.reddit = Reddit(self.get)
        self.reuters = Reuters(self.get)
        self.tiktok = Tiktok(self.get)
        self.trustpilot = Trustpilot(self.get)
        self.twitter = Twitter(self.get)
        self.youtube = Youtube(self.get)

    def get(self, path: str, params: Mapping[str, Any] | None = None) -> Any:
        raise NotImplementedError

    def contacts(
        self,
        *,
        domain: str,
        pages: int | None = None,
        match_email_domain: bool | None = None,
    ) -> ContactsResponse:
        """Website Contacts: `GET /v1/contacts`

        The company's own website, read live. The home page first, then up to seven pages it links to on the same site, contact and imprint pages first. Every email, phone, profile, and address lists the pages it came from. Nothing is guessed: an address that is not on the site is not returned.

        - GET /v1/contacts?domain=stripe.com

        - GET /v1/contacts?domain=https://www.gitlab.com/&pages=3&match_email_domain=true

        - One website is one item, whatever it publishes. A site that does not load is not charged.

        Response time: 1–4 s typical, 45 s limit. Page fetch.

        Args:
            domain: The site, as `stripe.com` or a full URL; the path is ignored. Public hostnames only: IP addresses and localhost are rejected.
            pages: Pages to read at most, the home page included. 1 to 8, default 5.
            match_email_domain: `true` to keep only emails on the site's own domain. Default `false`.
        """
        return self.get('/v1/contacts', {'domain': domain, 'pages': pages, 'match_email_domain': match_email_domain})

    def domain(
        self,
        *,
        domain: str,
    ) -> DomainResponse:
        """Domain Profile: `GET /v1/domain`

        Runs live DNS lookups (A, AAAA, MX, NS, TXT SPF/DMARC), queries official RDAP registration data, and inspects the site's headers, homepage signatures, robots.txt, sitemap.xml, and llms.txt. Built for B2B lead enrichment, security triage, and AI research agents.

        - GET /v1/domain?domain=vercel.com

        - GET /v1/domain?domain=https://linear.app

        Response time: 1–3 s typical, 25 s limit. Page fetch.

        Args:
            domain: Public domain or website URL, such as `stripe.com` or `https://stripe.com`.
        """
        return self.get('/v1/domain', {'domain': domain})

    def google_ai_mode(
        self,
        *,
        q: str,
        country: str | None = None,
    ) -> GoogleAiModeResponse:
        """Answers: `GET /v1/google-ai-mode`

        Asks the question in Google's AI Mode tab. Product cards, a product's name linked to some page that mentions it, are not counted as sources.

        - GET /v1/google-ai-mode?q=best project management software for small teams

        - GET /v1/google-ai-mode?q=best crm for startups&country=gb

        Response time: 10–40 s typical, 85 s limit. Live AI answer: AI Mode writes its answer after the page loads; the request waits until its text stops growing.

        Args:
            q: The question, as a person would type it, up to 500 characters.
            country: Two-letter country code the question is asked from, such as `us` or `gb`. Defaults to `us`.
        """
        return self.get('/v1/google-ai-mode', {'q': q, 'country': country})

    def google_ai_overview(
        self,
        *,
        q: str,
        country: str | None = None,
    ) -> GoogleAiOverviewResponse:
        """AI Overviews: `GET /v1/google-ai-overview`

        Searches Google and reads the AI Overview above the results, the part behind Show more included. Google shows one on some searches only, so answer is null on the rest; that is a successful, billed request. Product cards are not counted as sources.

        - GET /v1/google-ai-overview?q=best project management software for small teams

        - GET /v1/google-ai-overview?q=best crm for startups&country=gb

        Response time: 10–35 s typical, 75 s limit. Live AI answer: The AI Overview is written into the results page after it loads; the request waits until its text stops growing.

        Args:
            q: The question, as a person would type it, up to 500 characters.
            country: Two-letter country code the question is asked from, such as `us` or `gb`. Defaults to `us`.
        """
        return self.get('/v1/google-ai-overview', {'q': q, 'country': country})

    def google_news(
        self,
        *,
        q: str | None = None,
        when: str | None = None,
        topic: str | None = None,
        topic_token: str | None = None,
        section_token: str | None = None,
        story_token: str | None = None,
        publication_token: str | None = None,
        location: str | None = None,
        language: str | None = None,
        country: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> GoogleNewsResponse:
        """Articles: `GET /v1/google-news`

        A listing is one page. Keyword search reads up to 10 pages of about 10 results: next_cursor, sent back as cursor, opens the next one. Results carry the publisher url and google_url.

        - GET /v1/google-news

        - GET /v1/google-news?topic=WORLD&country=us

        - GET /v1/google-news?q=inflation&when=1h

        - GET /v1/google-news?q=inflation&when=1h&page=2

        - With q: Google Search's News tab. Otherwise news.google.com, in order story_token, publication_token, topic_token, location, topic, else /home.

        Response time: 4–19 s typical, 60 s limit. Page fetch.

        Args:
            q: Search query, run on Google Search's News tab. Omit for home, `topic`, or token listings.
            when: With `q`: `1h`, `1d`, `7d`, or `1y`.
            topic: `HEADLINES`, `WORLD`, `NATION`, `BUSINESS`, `TECHNOLOGY`, `ENTERTAINMENT`, `SPORTS`, `SCIENCE`, or `HEALTH`.
            topic_token: Google News `/topics/<token>` from the listing.
            section_token: Needs `topic_token` or `publication_token`.
            story_token: Full Coverage cluster from `results[].story.story_token`.
            publication_token: Publisher page from `results[].source.publication_token`.
            location: Geo section slug, e.g. `New York`.
            language: ISO 639-1. Default `en`. Edition language.
            country: ISO 3166-1 alpha-2. Default `us`. Edition country.
            page: With `q` only, about 10 results a page; a listing is one page. Page to open, 1 to 10. Default 1. Send `page` or `cursor`, not both.
            cursor: With `q` only, about 10 results a page; a listing is one page. `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/google-news', {'q': q, 'when': when, 'topic': topic, 'topic_token': topic_token, 'section_token': section_token, 'story_token': story_token, 'publication_token': publication_token, 'location': location, 'language': language, 'country': country, 'page': page, 'cursor': cursor})

    def google_search(
        self,
        *,
        q: str,
        language: str | None = None,
        country: str | None = None,
        when: str | None = None,
        from_: str | None = None,
        to: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> GoogleSearchResponse:
        """Search Results: `GET /v1/google-search`

        One Google results page per request. Organic hits come with real destination URLs, source, date, and sitelinks. Page size is 10 organic results. next_cursor, sent back as cursor, opens the next 10 hits; page opens one directly (page 10 is start=90).

        - GET /v1/google-search

        - q is required. language is the interface language; country sets where the search is made from (default us).

        - page is 1 to 10, default 1. Each page is one request.

        Response time: 6–21 s typical, 60 s limit. Page fetch.

        Args:
            q: Search query. Supports operators such as `site:`.
            language: ISO 639-1 interface language. Default `en`.
            country: ISO 3166-1 alpha-2 country the search is made from. Default `us`.
            when: Google's time filter: `1h`, `1d`, `7d`, `1m`, or `1y` for results from the past hour, day, week, month, or year.
            from_: Start of a custom date range, `YYYY-MM-DD`. Send from, to, or both, instead of when.
            to: End of a custom date range, `YYYY-MM-DD`.
            page: Page to open, 1 to 10. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return self.get('/v1/google-search', {'q': q, 'language': language, 'country': country, 'when': when, 'from': from_, 'to': to, 'page': page, 'cursor': cursor})

    def google_trends(
        self,
        *,
        q: str,
        geo: str | None = None,
        date: str | None = None,
        search_type: str | None = None,
        category: int | None = None,
    ) -> GoogleTrendsResponse:
        """Trends Reports: `GET /v1/google-trends`

        One Trends report per request, as the explore page draws it. Several keywords are compared on one scale, as Trends compares them. Values are relative (0 to 100), not search volumes.

        - GET /v1/google-trends

        - q is required: one keyword, or up to five separated by commas.

        - geo is a country or region code (US, US-CA); leave it out for worldwide. date is one of Trends' ranges (default today 12-m) or two dates.

        - A keyword with too little data returns interest_over_time null, and the call is not charged.

        Response time: 3–10 s typical, 60 s limit. Page fetch: The charts come from Trends' own API: one call lists them, then every chart is fetched at once. Trends refuses calls from one address often, and a refused call is sent again from another.

        Args:
            q: One to five keywords, separated by commas, each 100 characters at most.
            geo: ISO 3166 country (`US`) or region (`US-CA`). Default worldwide.
            date: `now 1-H`, `now 4-H`, `now 1-d`, `now 7-d`, `today 1-m`, `today 3-m`, `today 12-m`, `today 5-y`, `all`, or two dates such as `2024-01-01 2024-12-31` (from 2004). Default `today 12-m`.
            search_type: `web`, `images`, `news`, `shopping`, or `youtube`. Default `web`.
            category: A Trends category id, the `cat` in a trends.google.com explore link, such as `71` (Food & Drink) or `18` (Shopping). Interest is then counted within that category, which tells apart meanings of one word (apple the fruit, Apple the company). Default: every category.
        """
        return self.get('/v1/google-trends', {'q': q, 'geo': geo, 'date': date, 'search_type': search_type, 'category': category})

    def map(
        self,
        *,
        url: str,
        search: str | None = None,
        max_urls: float | str | None = None,
        include_subdomains: bool | None = None,
    ) -> MapResponse:
        """Site URLs: `GET /v1/map`

        Fetches robots.txt, follows sitemap indexes (up to 8 XML sitemaps), reads llms.txt, and extracts links from the starting page—all over plain HTTP with zero browser overhead. Static assets (images, CSS, JS, fonts) are filtered out automatically. Use search to narrow the list to docs, pricing, or product pages before calling /v1/scrape.

        - GET /v1/map?url=https://clair.im

        - GET /v1/map?url=stripe.com&search=pricing&max_urls=50

        - GET /v1/map?url=https://example.com&include_subdomains=true

        Response time: 1–4 s typical, 30 s limit. Page fetch.

        Args:
            url: The website domain or starting URL, such as `https://example.com` or `example.com`. Public hostnames only.
            search: Case-insensitive keyword filter applied to discovered URLs (space-separated tokens must all appear in the URL).
            max_urls: Maximum number of URLs to return (`1` to `1000`). Default `200`.
            include_subdomains: `true` to keep URLs on subdomains of the target domain (e.g. `docs.example.com`). Default `false`.
        """
        return self.get('/v1/map', {'url': url, 'search': search, 'max_urls': max_urls, 'include_subdomains': include_subdomains})

    def scrape(
        self,
        *,
        url: str,
        render: bool | None = None,
        format: str | None = None,
        include_links: bool | None = None,
        max_chars: float | str | None = None,
        country: str | None = None,
        session: str | None = None,
        wait_for: str | None = None,
        wait_ms: float | str | None = None,
        actions: Sequence[Mapping[str, Any]] | None = None,
    ) -> ScrapeResponse:
        """Web Pages: `GET /v1/scrape`

        http and https URLs on public hostnames. A direct fetch first, then unblocking networks that get past bot checks, then a browser as the last resort; render=true goes straight to the browser. format=markdown or format=text returns the main content only, with absolute links; every format costs the same. country, session, wait_for, wait_ms and actions say where the page is loaded from, as whom, and what is done on it first; the last three load it in a browser, at the render rate. rendered says whether a browser loaded the page; status is the code the page answered with.

        - GET /v1/scrape?url=https://news.ycombinator.com/

        - GET /v1/scrape?url=https://react.dev/&render=true

        - GET /v1/scrape?url=https://en.wikipedia.org/wiki/Web_scraping&format=markdown

        - GET /v1/scrape?url=https://www.ikea.com/de/de/&country=de

        - GET /v1/scrape?url=https://example.com/products&actions=[{"type":"click","selector":"#load-more"},{"type":"wait_for","selector":".product:nth-child(40)"}]

        - A session is opened by its first call and forgotten 10 minutes after the last page it was served. Send its calls one after another: of two at once, the later to finish leaves its cookies.

        - When a step cannot be done, the call answers 422 action_failed naming the step, and is not charged.

        - status is the target page’s own status, so a 404 page comes back as a 200 response with status 404.

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            url: The page, with `http://` or `https://`. Public hostnames only: IP addresses, localhost, custom ports, and URLs with a username or password are rejected.
            render: `true` to load the page in a browser first, for content built in JavaScript. Billed at the render rate. Default `false`.
            format: `html` (default) for the whole page, `markdown` for its main content as markdown, or `text` for its main content as plain text. Markdown and text leave out scripts, styles, menus, headers and footers, and make links absolute. Same price for each.
            include_links: `true` to also return `page.links[]`, the deduplicated absolute HTTP(S) links found on the page (up to 500). Default `false`.
            max_chars: Cap the returned content length (`200` to `500000` characters) at a paragraph or word boundary so AI agents stay inside their context budget. Sets `page.truncated: true` when shortened.
            country: Load the page from an IP in this country, a two-letter code such as `de`. Same price. Left out, the page is loaded from the United States.
            session: A name of your choosing, such as `cart-1` (up to 64 letters, digits, `-` and `_`). Calls with the same name load their pages as one visitor: the same IP, with the cookies the sites set so far, with or without a browser. Kept for 10 minutes after its last page. Its country is set by its first call.
            wait_for: Read the page once an element is on it, given as a CSS selector such as `#results`; waits up to 10 seconds. Loads the page in a browser, at the render rate.
            wait_ms: Wait this long before the page is read, `100` to `10000` milliseconds. Loads the page in a browser, at the render rate.
            actions: Steps to do on the page before it is read: a JSON list of up to 20, URL-encoded, such as `[{"type":"click","selector":"#load-more"}]`. Types: `click` {selector}, `fill` {selector, value}, `select` {selector, value}, `press` {key: Enter, Tab, Escape, an arrow, PageUp, PageDown, Home or End}, `scroll` {to: bottom or top, or selector}, `wait` {ms}, `wait_for` {selector}. After each step the page gets time to answer. Password fields are never filled. Loads the page in a browser, at the render rate.
        """
        return self.get('/v1/scrape', {'url': url, 'render': render, 'format': format, 'include_links': include_links, 'max_chars': max_chars, 'country': country, 'session': session, 'wait_for': wait_for, 'wait_ms': wait_ms, 'actions': actions})

    def screenshot(
        self,
        *,
        url: str,
        format: str | None = None,
        width: float | str | None = None,
        height: float | str | None = None,
        full_page: bool | None = None,
        dark_mode: bool | None = None,
        delay_ms: float | str | None = None,
    ) -> ScreenshotResponse:
        """Page Screenshot & PDF: `GET /v1/screenshot`

        Opens the page in headless Chromium with images, stylesheets, and web fonts enabled while blocking third-party ad and analytics trackers. Returns the capture as base64 alongside final_url, HTTP status, title, dimensions, and byte size. When called through Clair's remote MCP server, PNG and JPEG captures are returned directly as MCP image content blocks.

        - GET /v1/screenshot?url=https://linear.app/

        - GET /v1/screenshot?url=https://stripe.com/pricing&format=jpeg&full_page=true

        - GET /v1/screenshot?url=https://clair.im/pricing&format=pdf&dark_mode=true

        Response time: 3–9 s typical, 45 s limit. Browser render: Headless Chromium renders the page with images, styles, and web fonts before capturing a PNG, JPEG, or PDF.

        Args:
            url: The page to capture, with `http://` or `https://`. Public hostnames only.
            format: Output format: `png` (default), `jpeg`, or `pdf`.
            width: Viewport width in pixels (`320` to `1920`). Default `1280`.
            height: Viewport height in pixels (`320` to `1440`). Default `800`.
            full_page: `true` to capture the full scrollable page height (for `png` and `jpeg`). Default `false`.
            dark_mode: `true` to emulate `prefers-color-scheme: dark`. Default `false`.
            delay_ms: Extra milliseconds to wait after load before capturing (`0` to `5000`). Default `0`.
        """
        return self.get('/v1/screenshot', {'url': url, 'format': format, 'width': width, 'height': height, 'full_page': full_page, 'dark_mode': dark_mode, 'delay_ms': delay_ms})


class AsyncAmazon:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def search(
        self,
        *,
        q: str | None = None,
        category_id: str | None = None,
        seller_id: str | None = None,
        sort_by: str | None = None,
        min_price: float | str | None = None,
        max_price: float | str | None = None,
        brand: str | None = None,
        prime: bool | None = None,
        min_rating: float | str | None = None,
        condition: str | None = None,
        deals: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonSearchResponse:
        """Products: `GET /v1/amazon/search`

        q maps to Amazon's k parameter. category_id limits results to one browse node; seller_id to one seller's listings, as on their storefront. Price, brand, Prime, rating, condition, and deal filters map to Amazon's own search refinements. Sponsored cards are kept and flagged with sponsored: true.

        - GET /v1/amazon/search?q=mechanical+keyboard

        - GET /v1/amazon/search?category_id=12879431&sort_by=reviews

        - GET /v1/amazon/search?q=wireless+mouse&brand=Logitech&max_price=30&prime=true

        - GET /v1/amazon/search?seller_id=AWZI6BA70DZZD

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            q: Product keyword. Required unless `category_id` or `seller_id` is set.
            category_id: Numeric browse node, e.g. `12879431`, from `GET /v1/amazon/categories` or a best-seller page.
            seller_id: Only this seller's listings, e.g. `AWZI6BA70DZZD`, from `offers[].seller.seller_id` or a product's `sold_by`. Sponsored cards are dropped.
            sort_by: `relevance` (default), `price_low_to_high`, `price_high_to_low`, `reviews`, `newest`, or `best_sellers`.
            min_price: Lowest price, in the marketplace currency.
            max_price: Highest price, in the marketplace currency.
            brand: Brand name, e.g. `Logitech`. No commas.
            prime: `true` for Prime-eligible items only. Amazon US only; other countries return 400.
            min_rating: `4` for Amazon's 4 Stars & Up filter.
            condition: `new`, `used`, or `renewed`. A condition the marketplace does not offer returns 400.
            deals: `coupons`, `todays_deals`, or `all_discounts`.
            page: Page to open, 1 to 10. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Delivery postal code in that country, e.g. `10001`. Prices, stock, delivery dates, and the buy-box seller follow it. A call with it is billed at the endpoint's delivery-postcode rate.
        """
        return await self.get('/v1/amazon/search', {'q': q, 'category_id': category_id, 'seller_id': seller_id, 'sort_by': sort_by, 'min_price': min_price, 'max_price': max_price, 'brand': brand, 'prime': prime, 'min_rating': min_rating, 'condition': condition, 'deals': deals, 'page': page, 'cursor': cursor, 'country': country, 'zip_code': zip_code})

    async def product(
        self,
        *,
        asin: str,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonProductResponse:
        """Product Details: `GET /v1/amazon/product`

        Price, availability, monthly sales, Amazon's review summary with the aspects reviews mention, gallery, bullets, description, breadcrumb categories, best-sellers rank, specification tables, identifiers, variants, and book formats from one product page.

        - GET /v1/amazon/product?asin=B0CF3VGQFL

        Response time: 2–5 s typical, 60 s limit. Page fetch.

        Args:
            asin: 10-character Amazon ASIN.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Delivery postal code in that country, e.g. `10001`. Prices, stock, delivery dates, and the buy-box seller follow it. A call with it is billed at the endpoint's delivery-postcode rate.
        """
        return await self.get('/v1/amazon/product', {'asin': asin, 'country': country, 'zip_code': zip_code})

    async def reviews(
        self,
        *,
        asin: str,
        country: str,
        zip_code: str | None = None,
    ) -> AmazonReviewsResponse:
        """Reviews: `GET /v1/amazon/reviews`

        Reads the reviews a product page shows, up to about 13. country=us is not supported: it returns 400 without a charge. The other nine marketplaces work. The product page shows only its top reviews, so there is no page parameter.

        - GET /v1/amazon/reviews?asin=B0CF3VGQFL&country=ca

        Response time: 2–4 s typical, 60 s limit. Page fetch.

        Args:
            asin: 10-character Amazon ASIN.
            country: Marketplace: `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. `us` is not supported.
            zip_code: Delivery postal code in that country, e.g. `10001`. Prices, stock, delivery dates, and the buy-box seller follow it. A call with it is billed at the endpoint's delivery-postcode rate.
        """
        return await self.get('/v1/amazon/reviews', {'asin': asin, 'country': country, 'zip_code': zip_code})

    async def offers(
        self,
        *,
        asin: str,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonOffersResponse:
        """Offers: `GET /v1/amazon/offers`

        Reads Amazon's all-offers panel: condition, price, delivery, ships-from, and the seller with their rating.

        - GET /v1/amazon/offers?asin=1098145356

        Response time: 2–4 s typical, 60 s limit. Page fetch.

        Args:
            asin: 10-character Amazon ASIN.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Delivery postal code in that country, e.g. `10001`. Prices, stock, delivery dates, and the buy-box seller follow it. A call with it is billed at the endpoint's delivery-postcode rate.
        """
        return await self.get('/v1/amazon/offers', {'asin': asin, 'country': country, 'zip_code': zip_code})

    async def lookup(
        self,
        *,
        gtin: str,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonLookupResponse:
        """GTIN Lookup: `GET /v1/amazon/lookup`

        Searches amazon.com for the barcode and returns the matching product cards.

        - GET /v1/amazon/lookup?gtin=9781098145354

        Response time: 2–4 s typical, 60 s limit. Page fetch.

        Args:
            gtin: UPC (12), EAN (13), GTIN-8, GTIN-14, or ISBN-10.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Delivery postal code in that country, e.g. `10001`. Prices, stock, delivery dates, and the buy-box seller follow it. A call with it is billed at the endpoint's delivery-postcode rate.
        """
        return await self.get('/v1/amazon/lookup', {'gtin': gtin, 'country': country, 'zip_code': zip_code})

    async def seller(
        self,
        *,
        seller_id: str,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonSellerResponse:
        """Seller Profiles: `GET /v1/amazon/seller`

        Reads the seller's page. seller_id comes from GET /v1/amazon/offers.

        - GET /v1/amazon/seller?seller_id=AWZI6BA70DZZD

        Response time: 1–3 s typical, 60 s limit. Page fetch.

        Args:
            seller_id: Amazon seller id, e.g. `A245R8VFMDKNT1`, from an offer's `seller.seller_id`.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Delivery postal code in that country, e.g. `10001`. Prices, stock, delivery dates, and the buy-box seller follow it. A call with it is billed at the endpoint's delivery-postcode rate.
        """
        return await self.get('/v1/amazon/seller', {'seller_id': seller_id, 'country': country, 'zip_code': zip_code})

    async def bestsellers(
        self,
        *,
        category: str,
        node_id: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonBestsellersResponse:
        """Best Sellers: `GET /v1/amazon/bestsellers`

        Reads one Best Sellers page: 30 ranked products per page, 2 pages per category, plus its subcategories.

        - GET /v1/amazon/bestsellers?category=electronics

        - GET /v1/amazon/bestsellers?category=electronics&node_id=281407&page=2

        Response time: 1–3 s typical, 60 s limit. Page fetch.

        Args:
            category: Best-seller slug, e.g. `electronics` or `books`.
            node_id: Subcategory node from `subcategories[]`.
            page: Amazon ranks 30 a page, 60 in all. Page to open, 1 to 2. Default 1. Send `page` or `cursor`, not both.
            cursor: Amazon ranks 30 a page, 60 in all. `next_cursor` from the previous response. Send it with the same other parameters.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Accepted and ignored: best-seller lists are read without a delivery postcode, at the usual rate.
        """
        return await self.get('/v1/amazon/bestsellers', {'category': category, 'node_id': node_id, 'page': page, 'cursor': cursor, 'country': country, 'zip_code': zip_code})

    async def categories(
        self,
        *,
        category: str | None = None,
        node_id: str | None = None,
        country: str | None = None,
        zip_code: str | None = None,
    ) -> AmazonCategoriesResponse:
        """Categories: `GET /v1/amazon/categories`

        Without parameters, lists top-level departments. With category and node_id, lists that node's children.

        - GET /v1/amazon/categories

        - GET /v1/amazon/categories?category=electronics

        Response time: 1–3 s typical, 60 s limit. Page fetch.

        Args:
            category: Department slug. Omit for the top level.
            node_id: Subcategory node. Needs `category`.
            country: Marketplace: `us` (default), `gb`, `ca`, `au`, `in`, `de`, `es`, `nl`, `be`, or `jp`. Sets the Amazon domain, currency, and request location.
            zip_code: Accepted and ignored: best-seller lists are read without a delivery postcode, at the usual rate.
        """
        return await self.get('/v1/amazon/categories', {'category': category, 'node_id': node_id, 'country': country, 'zip_code': zip_code})


class AsyncAp:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def search(
        self,
        *,
        q: str | None = None,
        section: str | None = None,
        topic: str | None = None,
        sort: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> ApSearchResponse:
        """Headlines: `GET /v1/ap/search`

        Pass q, section, or topic, not several. Search pages with page (1 to 20) or cursor. A section or topic hub is one page, so it takes neither. Listing authors[] is empty. Search cards carry a summary; section and topic cards rarely do.

        - GET /v1/ap/search

        - GET /v1/ap/search?section=us-news

        - GET /v1/ap/search?q=hurricane&sort=newest&page=1

        Response time: 1–2 s typical, 60 s limit. Page fetch.

        Args:
            q: Site search. Omit for a section or topic hub. Do not send `section` or `topic` with `q`.
            section: `world-news` (default), `us-news`, `politics`, `business`, `technology`, `science`, `health`, `sports`, `entertainment`, `oddities`, `lifestyle`, `climate-and-environment`, or `religion`.
            topic: `apnews.com/hub/` slug. Mutually exclusive with `section` and `q`.
            sort: With `q`: `relevance`, `newest`, or `oldest`.
            page: With `q` only; a section or topic hub is one page. Page to open, 1 to 20. Default 1. Send `page` or `cursor`, not both.
            cursor: With `q` only; a section or topic hub is one page. `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/ap/search', {'q': q, 'section': section, 'topic': topic, 'sort': sort, 'page': page, 'cursor': cursor})

    async def article(
        self,
        *,
        url: str,
    ) -> ApArticleResponse:
        """Articles: `GET /v1/ap/article`

        url must be an https://apnews.com/article/ link. Authors and tags live on this page.

        - GET /v1/ap/article?url=

        - access is always free. highlights is always empty.

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            url: Article URL, usually a `url` from a search result on this API.
        """
        return await self.get('/v1/ap/article', {'url': url})


class AsyncBloomberg:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def search(
        self,
        *,
        q: str | None = None,
        section: str | None = None,
        sort: str | None = None,
        type: str | None = None,
        time: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> BloombergSearchResponse:
        """Headlines: `GET /v1/bloomberg/search`

        Omit q for a section rail (latest by default). With q, page is 1 to 50. Either way, next_cursor sent back as cursor opens the next page. Search hits may have premium: null.

        - GET /v1/bloomberg/search

        - GET /v1/bloomberg/search?section=markets

        - GET /v1/bloomberg/search?q=inflation&sort=newest&page=1

        Response time: 1–2 s typical, 40 s limit. Page fetch.

        Args:
            q: Site search. Omit for a section rail. Send `q` or `section`, not both.
            section: `latest` (default), `markets`, `economics`, `technology`, `politics`, `industries`, `finance`, `wealth`, `pursuits`, `green`, `crypto`, `ai`, `opinion`, `businessweek`, `deals`, or `citylab`.
            sort: With `q`: `relevance`, `newest`, or `oldest`.
            type: With `q`: `article`, `video`, `audio`, `graphics`, or `businessweek`.
            time: With `q`: `1d`, `1w`, or `1m`.
            page: With `q`: page to open, 1 to 50. Default 1. A section rail pages by `cursor` only. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response, to open the next page of a search or a section rail.
        """
        return await self.get('/v1/bloomberg/search', {'q': q, 'section': section, 'sort': sort, 'type': type, 'time': time, 'page': page, 'cursor': cursor})

    async def article(
        self,
        *,
        url: str,
    ) -> BloombergArticleResponse:
        """Articles: `GET /v1/bloomberg/article`

        url must be a bloomberg.com /news/articles/ link. Metered stories return public paragraphs and body_truncated true.

        - GET /v1/bloomberg/article?url=

        - Read article.paragraphs, access, and body_truncated.

        Response time: 1–3 s typical, 40 s limit. Page fetch.

        Args:
            url: Article URL, usually a `url` from a search result on this API.
        """
        return await self.get('/v1/bloomberg/article', {'url': url})


class AsyncFacebook:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def page(
        self,
        *,
        page: str,
    ) -> FacebookPageResponse:
        """Pages: `GET /v1/facebook/page`

        page takes a username such as NASA, a numeric id, or a facebook.com link, profile.php?id= links included. A business's intro adds its phone, email, address, price range, and rating. page_id is the id the Ad Library knows the Page by: pass it to Ads for the Page's ads. A Page or profile that does not exist, or is not public, returns 404.

        - GET /v1/facebook/page?page=NASA

        - GET /v1/facebook/page?page=https://www.facebook.com/BluestoneLane

        Response time: 1–6 s typical, 40 s limit. Page fetch.

        Args:
            page: The Page's or profile's username, such as `NASA`, its numeric id, or a facebook.com link to it.
        """
        return await self.get('/v1/facebook/page', {'page': page})

    async def posts(
        self,
        *,
        page: str,
        newer_than: str | None = None,
        cursor: str | None = None,
    ) -> FacebookPostsResponse:
        """Posts: `GET /v1/facebook/posts`

        page takes the same username, id, or link as Pages. Each request returns about ten posts, newest first; send next_cursor back as cursor for the ten before them. Reaction, comment, and share counts are exact. Photos and videos come with their links, which Facebook signs and which stop working after a few days. Comments returns a post's top comments.

        - GET /v1/facebook/posts?page=NASA

        - GET /v1/facebook/posts?page=NASA&cursor=<next_cursor>

        Response time: 5–32 s typical, 60 s limit. Page fetch: Facebook loads a timeline a few posts at a time, so the page is fetched and its posts are paged in, ten to a request.

        Args:
            page: The Page's or profile's username, such as `NASA`, its numeric id, or a facebook.com link to it.
            newer_than: Only posts published at or after this date (`2026-11-01`, from midnight UTC) or time (`2026-11-01T09:00:00Z`). Pinned posts older than it are dropped too. Paging stops once a page reaches older ones (next_cursor is null), so a pull of what is new since your last run ends by itself. A call costs the same with it.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/facebook/posts', {'page': page, 'newer_than': newer_than, 'cursor': cursor})

    async def comments(
        self,
        *,
        post: str,
    ) -> FacebookCommentsResponse:
        """Comments: `GET /v1/facebook/comments`

        post takes a link to a post or photo on a Page, a profile, or a public group: a /posts/ link as Posts returns it, a permalink.php or story.php link, or a photo link. A request returns the ten or so most relevant comments Facebook shows on the post page and no next_cursor; total_results is how many the post has. Replies are not read, only how many each comment has. Reels and videos are not supported. A post that does not exist, or is not public, returns 404.

        - GET /v1/facebook/comments?post=https://www.facebook.com/NASA/posts/pfbid02agzdfha1rfxszzJ1uK6TnN5oyL5wwNMNTrrUTyzj1aQZF9oZ2qfw3bLoHeJwhgw1l

        Response time: 1–8 s typical, 40 s limit. Page fetch.

        Args:
            post: A link to the post or photo, such as `https://www.facebook.com/NASA/posts/pfbid0…`. Posts returns it as results[].url.
        """
        return await self.get('/v1/facebook/comments', {'post': post})

    async def post(
        self,
        *,
        post: str,
    ) -> FacebookPostResponse:
        """Post Details: `GET /v1/facebook/post`

        post takes a link to a post or photo, as Posts returns it in results[].url. The post comes back shaped as a Posts result: its text, photos and video, reaction counts by type, comment and share counts, and its author. A post that does not exist, or is not public, returns 404 and is not charged. Its comments are the Comments endpoint.

        - GET /v1/facebook/post?post=https://www.facebook.com/NASA/posts/pfbid02agzdfha1rfxszzJ1uK6TnN5oyL5wwNMNTrrUTyzj1aQZF9oZ2qfw3bLoHeJwhgw1l

        Response time: 1–6 s typical, 60 s limit. Page fetch.

        Args:
            post: A link to the post or photo, such as `https://www.facebook.com/NASA/posts/pfbid0…`. Posts returns it as results[].url.
        """
        return await self.get('/v1/facebook/post', {'post': post})

    async def reels(
        self,
        *,
        page: str,
        cursor: str | None = None,
    ) -> FacebookReelsResponse:
        """Reels: `GET /v1/facebook/reels`

        One page of about ten reels from a page or profile, newest first: each reel's caption, date, duration, cover image, video file, and views, likes, comments, and shares where Facebook shows them. A page with no reels returns an empty list. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/facebook/reels?page=natgeo

        Response time: 2–10 s typical, 60 s limit. Page fetch.

        Args:
            page: A page or profile: a username such as `natgeo`, a numeric id, or a link to it.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/facebook/reels', {'page': page, 'cursor': cursor})

    async def ads(
        self,
        *,
        query: str | None = None,
        page_id: str | None = None,
        country: str | None = None,
        active_status: str | None = None,
        media_type: str | None = None,
        ad_type: str | None = None,
        exact_phrase: bool | None = None,
        from_: str | None = None,
        to: str | None = None,
        cursor: str | None = None,
    ) -> FacebookAdsResponse:
        """Ads: `GET /v1/facebook/ads`

        Searches the Ad Library as its website does: query by keyword, page_id for one Page's ads (Facebook Pages returns a Page's page_id), or both. Each request returns about fifty ads; send next_cursor back as cursor for the next fifty. total_results is the Library's own count, which stops at 50,000 (50001 means more). Ads run on Facebook, Instagram, Messenger, Threads, and the Audience Network alike. ad_type=political searches political and issue ads, which carry who paid for them, spend, impressions, and reach; from and to keep the ads that ran in a date window.

        - GET /v1/facebook/ads?query=running%20shoes

        - GET /v1/facebook/ads?page_id=20409006880&active_status=all

        - GET /v1/facebook/ads?query=coffee&country=GB&media_type=video

        - GET /v1/facebook/ads?query=climate&ad_type=political&active_status=all&from=2026-11-01&to=2026-11-30

        Response time: 5–14 s typical, 60 s limit. Page fetch: The Ad Library shows thirty ads and loads the rest ten at a time, so the search is fetched and its ads are paged in, fifty to a request.

        Args:
            query: Keywords, as typed in the Library's search box. Give query, page_id, or both.
            page_id: A Page's numeric id, such as `20409006880`, for that Page's ads only. Facebook Pages returns it as page.page_id.
            country: Where the ads ran: an ISO 3166-1 alpha-2 code such as `US` or `GB`, or `ALL`. Default `US`.
            active_status: `active` (default), `inactive`, or `all`.
            media_type: `all` (default), `image`, `video`, `meme`, or `none`.
            ad_type: `all` (default), or `political` for political and issue ads, which carry paid_for_by, spend, impressions, and reach.
            exact_phrase: `true` to match query as an exact phrase. Default `false`, any of its words. Needs query.
            from_: Keep ads that ran on or after this day, `YYYY-MM-DD`, whenever they started.
            to: Keep ads that ran on or before this day, `YYYY-MM-DD`.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters. It grows as you page: a search goes about 800 ads deep.
        """
        return await self.get('/v1/facebook/ads', {'query': query, 'page_id': page_id, 'country': country, 'active_status': active_status, 'media_type': media_type, 'ad_type': ad_type, 'exact_phrase': exact_phrase, 'from': from_, 'to': to, 'cursor': cursor})


class AsyncGlassdoor:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def jobs(
        self,
        *,
        q: str,
        location: str | None = None,
        workplace_type: str | None = None,
        job_type: str | None = None,
        posted: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> GlassdoorJobsResponse:
        """Jobs: `GET /v1/glassdoor/jobs`

        Public job cards only. job_type, workplace_type, pay band, and skills come from Glassdoor’s embedded listing data. location uses locKeyword, not Glassdoor’s IL/IC slug.

        - GET /v1/glassdoor/jobs?q=software+engineer

        - workplace_type=remote adds remoteWorkType=1. page is 1 to 10; next_cursor opens the next page.

        Response time: 1–7 s typical, 90 s limit. Page fetch.

        Args:
            q: Keyword Glassdoor searches over job titles.
            location: City or region. Mapped to Glassdoor's `locKeyword`.
            workplace_type: `remote`, `hybrid`, or `onsite`. `remote` adds Glassdoor’s remote filter.
            job_type: `full_time`, `part_time`, `contract`, `internship`, or `temporary`.
            posted: `1d`, `3d`, `7d`, or `14d`.
            page: Page to open, 1 to 10. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/glassdoor/jobs', {'q': q, 'location': location, 'workplace_type': workplace_type, 'job_type': job_type, 'posted': posted, 'page': page, 'cursor': cursor})

    async def job(
        self,
        *,
        job_id: str,
    ) -> GlassdoorJobResponse:
        """Job Details: `GET /v1/glassdoor/job`

        job_id is the numeric listing id from a search result.

        - GET /v1/glassdoor/job?job_id=1010264063760

        Response time: 24–40 s typical, 70 s limit. Browser render: Glassdoor only shows a job inside a browser, and its job page is slow to load there.

        Args:
            job_id: Numeric Glassdoor job listing id, from a search result.
        """
        return await self.get('/v1/glassdoor/job', {'job_id': job_id})

    async def companies(
        self,
        *,
        q: str,
    ) -> GlassdoorCompaniesResponse:
        """Company Search: `GET /v1/glassdoor/companies`

        Returns employer_id and slug for Company and Salaries. The slug is case-sensitive; take it from here rather than guessing it.

        - GET /v1/glassdoor/companies?q=stripe

        Response time: 1–4 s typical, 70 s limit. Page fetch.

        Args:
            q: Company name, up to 100 characters.
        """
        return await self.get('/v1/glassdoor/companies', {'q': q})

    async def company(
        self,
        *,
        url: str | None = None,
        employer_id: str | None = None,
        slug: str | None = None,
    ) -> GlassdoorCompanyResponse:
        """Company Profiles: `GET /v1/glassdoor/company`

        Reads the employer’s public reviews page. latest_reviews holds the newest reviews the page shows (usually 3); older reviews are not returned.

        - GET /v1/glassdoor/company?employer_id=9079&slug=Google

        Response time: 13–36 s typical, 90 s limit. Page fetch: Glassdoor guards its company pages with a bot check, and getting a page past it takes about 35 seconds.

        Args:
            url: A link to the company on any Glassdoor page: Overview, Reviews, Salaries, Jobs, Interviews, or a review. Send it in place of `employer_id` and `slug`.
            employer_id: Numeric Glassdoor employer id from company search. Required with `slug` unless `url` is sent.
            slug: Case-sensitive company slug from company search. Required with `employer_id` unless `url` is sent.
        """
        return await self.get('/v1/glassdoor/company', {'url': url, 'employer_id': employer_id, 'slug': slug})

    async def salaries(
        self,
        *,
        url: str | None = None,
        employer_id: str | None = None,
        slug: str | None = None,
        location: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> GlassdoorSalariesResponse:
        """Salaries: `GET /v1/glassdoor/salaries`

        Base and total pay P10–P90 for each job title, in Glassdoor’s order (most reported first). 10 titles per page, up to page 20. Figures are Glassdoor’s estimates from reported salaries, for the employer’s home country unless location names one of the states or cities in locations[].

        - GET /v1/glassdoor/salaries?employer_id=9079&slug=Google&page=2

        - GET /v1/glassdoor/salaries?employer_id=9079&slug=Google&location=London

        - next_cursor opens the next page, and is null after page 20.

        Response time: 13–38 s typical, 90 s limit. Page fetch: Glassdoor guards its company pages with a bot check, and getting a page past it takes about 35 seconds.

        Args:
            url: A link to the company on any Glassdoor page: Overview, Reviews, Salaries, Jobs, Interviews, or a review. Send it in place of `employer_id` and `slug`.
            employer_id: Numeric Glassdoor employer id from company search. Required with `slug` unless `url` is sent.
            slug: Case-sensitive company slug from company search. Required with `employer_id` unless `url` is sent.
            location: A name or location_id from `locations[]`, such as `London` or `IS2280`. Omit for the employer's home country.
            page: Page to open, 1 to 20. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/glassdoor/salaries', {'url': url, 'employer_id': employer_id, 'slug': slug, 'location': location, 'page': page, 'cursor': cursor})


class AsyncGoogleAds:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def ads(
        self,
        *,
        advertiser_id: str | None = None,
        domain: str | None = None,
        region: str | None = None,
        format: str | None = None,
        from_: str | None = None,
        to: str | None = None,
        cursor: str | None = None,
    ) -> GoogleAdsAdsResponse:
        """Ads: `GET /v1/google-ads/ads`

        One page of 40 ads from the Ads Transparency Center, the newest shown first as the Center lists them. advertiser_id takes an id from Advertisers or a link to the advertiser in the Center; domain takes the site the ads lead to, and finds every advertiser that runs ads for it. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/google-ads/ads?advertiser_id=AR16735076323512287233

        - GET /v1/google-ads/ads?domain=nike.com&region=GB&format=video

        - from and to go together and reach back one year: the Center filters dates no further. An ad counts when it was shown at some point in the range.

        - total_results is the lower end of the Center's count, which it gives as a range (total_range).

        Response time: 1–3 s typical, 40 s limit. Page fetch.

        Args:
            advertiser_id: An advertiser id such as `AR16735076323512287233`, from Advertisers, or a link to the advertiser in the Center. Give it, `domain`, or both.
            domain: The site the ads lead to, such as `nike.com`; a link works too.
            region: Ads shown in one country, ISO 3166-1 alpha-2 such as `US`. Default anywhere.
            format: `text`, `image`, or `video`. Default all.
            from_: Ads shown on or after this day, `YYYY-MM-DD`, within the last year. Needs `to`.
            to: Ads shown on or before this day, `YYYY-MM-DD`, today at the latest. Needs `from`.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/google-ads/ads', {'advertiser_id': advertiser_id, 'domain': domain, 'region': region, 'format': format, 'from': from_, 'to': to, 'cursor': cursor})

    async def advertisers(
        self,
        *,
        q: str,
    ) -> GoogleAdsAdvertisersResponse:
        """Advertisers: `GET /v1/google-ads/advertisers`

        Up to 50 advertisers whose verified name matches q, the ones with the most ads first, so the brand you mean comes before small advertisers with a similar name. Send an advertiser_id to Ads.

        - GET /v1/google-ads/advertisers?q=nike

        Response time: 1–3 s typical, 40 s limit. Page fetch.

        Args:
            q: An advertiser's name, or part of it.
        """
        return await self.get('/v1/google-ads/advertisers', {'q': q})


class AsyncGoogleMaps:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def search(
        self,
        *,
        q: str,
        country: str | None = None,
        latitude: float | None = None,
        longitude: float | None = None,
        zoom: int | None = None,
        places: int | None = None,
    ) -> GoogleMapsSearchResponse:
        """Places: `GET /v1/google-maps/search`

        One Maps results list per request: 20 places, or up to 120 with places, the most Google lists for one search; Google ends some lists sooner. Repeats removed. Put the area in q, or pass latitude and longitude to search around a point. Phone and website come with most places, storefronts (cafés, restaurants, dentists) included; price, the week's hours, and reviews are on GET /v1/google-maps/place. For more than one list holds, Area Search (GET /v1/google-maps/area) searches a square as a grid of tiles.

        - GET /v1/google-maps/search?q=plumbers+in+Denver

        - GET /v1/google-maps/search?q=dentist&latitude=41.8781&longitude=-87.6298&zoom=15&places=120

        - No paging: one call returns the whole list, so there is no page or cursor and next_cursor is always null. places sets how many it loads.

        Response time: 1–5 s typical, 90 s limit. Page fetch: Maps' results list, 20 places a request, with the requests for more places sent at once. No browser.

        Args:
            q: What and where, as typed into Maps: `coffee in Austin TX`.
            country: ISO 3166-1 alpha-2 country the search is made from. Default `us`. Results are in English.
            latitude: Center the map here. Send with `longitude`.
            longitude: Center the map here. Send with `latitude`.
            zoom: Map zoom 3 to 21 when `latitude` is set. Default 14.
            places: How many places to load, 1 to 120, and the most returned. Fewer come back when Google ends the list sooner. Default 20.
        """
        return await self.get('/v1/google-maps/search', {'q': q, 'country': country, 'latitude': latitude, 'longitude': longitude, 'zoom': zoom, 'places': places})

    async def area(
        self,
        *,
        q: str,
        latitude: float,
        longitude: float,
        radius_km: float | None = None,
        country: str | None = None,
    ) -> GoogleMapsAreaResponse:
        """Area Search: `GET /v1/google-maps/area`

        Searches a square around latitude and longitude, radius_km to each side, as a grid of Maps searches, and returns each place inside the square once. The square is searched first; a part whose list was full is split into four and searched again closer in, twice at most, so a call searches 1 to 21 map tiles. A sparse area is one tile. Put only the category in q (dentist, not dentist in Chicago): a q that names a place searches that place from every tile. Phone and website come with most places. tiles says how many tiles were searched and how many did not load.

        - GET /v1/google-maps/area?q=dentist&latitude=41.8818&longitude=-87.6298&radius_km=3

        - One tile takes a few seconds; a dense square, up to 21 tiles in three rounds, takes longer.

        - Billed per map tile searched, 1 to 21; a tile that did not load is free.

        Response time: 2–20 s typical, 150 s limit. Page fetch: Each map tile is a Maps search for up to 120 places. A full tile is split into four and searched again, in up to three rounds.

        Args:
            q: The category, as typed into Maps, without a place name: `dentist`, `coffee`.
            latitude: The square's center. Send with `longitude`.
            longitude: The square's center. Send with `latitude`.
            radius_km: From the center to each side of the square, 0.5 to 20 km. Default 5: a 10 x 10 km square.
            country: ISO 3166-1 alpha-2 country the search is made from. Default `us`. Results are in English.
        """
        return await self.get('/v1/google-maps/area', {'q': q, 'latitude': latitude, 'longitude': longitude, 'radius_km': radius_km, 'country': country})

    async def place(
        self,
        *,
        place_id: str,
        country: str | None = None,
    ) -> GoogleMapsPlaceResponse:
        """Place Details: `GET /v1/google-maps/place`

        place_id comes from a search result or any Google Places source. place.view is full or limited: the limited view has no review count, histogram, or reviews. reviews are up to five Google shows first, with their full text, the minute they were posted, and the owner's reply. review_topics is usually empty.

        - GET /v1/google-maps/place?place_id=ChIJszGcvzV0bIcR3_6j5Gru8sM

        - Returns 404 not_found when Google Maps has no place with that id.

        Response time: 1–3 s typical, 60 s limit. Page fetch: Maps' own data for the place, its hours and reviews included, in one request. No browser.

        Args:
            place_id: Google place id, such as `ChIJszGcvzV0bIcR3_6j5Gru8sM`, from a search result or any Google Places source.
            country: ISO 3166-1 alpha-2 country the page is loaded from. Default `us`.
        """
        return await self.get('/v1/google-maps/place', {'place_id': place_id, 'country': country})

    async def contacts(
        self,
        *,
        q: str,
        location: str,
    ) -> GoogleMapsContactsResponse:
        """Leads: `GET /v1/google-maps/contacts`

        Searches Maps for q in location and returns up to 20 places, each with its listing (title, place_id, coordinates, rating, category, address, phone, website) and what its website publishes: emails, other phone numbers, and links to its Facebook, Instagram, LinkedIn, X, TikTok, and YouTube. A place whose website lists no email still comes, with emails empty.

        - GET /v1/google-maps/contacts?q=dentist&location=Denver, USA

        - Takes 5 to 15 s. A website that has not answered within 20 s comes back with empty emails, phones, and social.

        Response time: 5–15 s typical, 75 s limit. Page fetch.

        Args:
            q: What to search Maps for: `dentist`, `plumber`, `coffee`.
            location: Where, as text: a city and its country, such as `Denver, USA`.
        """
        return await self.get('/v1/google-maps/contacts', {'q': q, 'location': location})


class AsyncIndeed:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def jobs(
        self,
        *,
        q: str,
        country: str | None = None,
        location: str | None = None,
        job_type: str | None = None,
        remote: bool | None = None,
        posted: str | None = None,
    ) -> IndeedJobsResponse:
        """Jobs: `GET /v1/indeed/jobs`

        q is required. country picks the Indeed site (15 countries; US by default). location maps to Indeed's l parameter. One page per search: narrow with location, job_type, remote, or posted. Job types and posted ages come in the site's own language.

        - GET /v1/indeed/jobs?q=software+engineer&location=United+States

        Response time: 1–3 s typical, 60 s limit. Page fetch.

        Args:
            q: Job title or keyword.
            country: The Indeed site to search, by ISO country code: `us` (default), `gb` (uk.indeed.com), `ca`, `au`, `in`, `de`, `fr`, `es`, `it`, `nl`, `ie`, `ch`, `sg`, `br`, or `jp`. Results and their links are that site's, in its language and currency.
            location: City, region, or country. Mapped to Indeed's `l`.
            job_type: `full_time`, `part_time`, `contract`, `internship`, or `temporary`.
            remote: `true` or `false`. Adds Indeed's remote filter.
            posted: `1d`, `3d`, `7d`, or `14d`.
        """
        return await self.get('/v1/indeed/jobs', {'q': q, 'country': country, 'location': location, 'job_type': job_type, 'remote': remote, 'posted': posted})

    async def job(
        self,
        *,
        job_id: str,
        country: str | None = None,
    ) -> IndeedJobResponse:
        """Job Details: `GET /v1/indeed/job`

        job_id is the job key from a search result. paragraphs holds the description; highlights are filled when it has headings for them. posted_at is the day the job was posted, null when Indeed says only "30+ days ago". valid_through is null, and company_logo and direct_apply are null when Indeed does not show them. An expired job returns 404 and is not charged.

        - GET /v1/indeed/job?job_id=e6489bd83820f079

        Response time: 1–2 s typical, 50 s limit. Page fetch.

        Args:
            job_id: 16-character hex Indeed job key, from a search result.
            country: The country of the search the job came from (`us` by default): a job opens only on its own country's Indeed site.
        """
        return await self.get('/v1/indeed/job', {'job_id': job_id, 'country': country})

    async def companies(
        self,
        *,
        q: str,
    ) -> IndeedCompaniesResponse:
        """Company Search: `GET /v1/indeed/companies`

        q is a company name. Each hit carries the company id the Company and Reviews endpoints take.

        - GET /v1/indeed/companies?q=blue+bottle

        Response time: 1–2 s typical, 50 s limit. Page fetch.

        Args:
            q: Company name.
        """
        return await self.get('/v1/indeed/companies', {'q': q})

    async def company(
        self,
        *,
        company: str,
    ) -> IndeedCompanyResponse:
        """Company Profiles: `GET /v1/indeed/company`

        company is a company id from Companies, or an indeed.com/cmp/ link such as a job result's company_url.

        - GET /v1/indeed/company?company=Google

        Response time: 1–2 s typical, 50 s limit. Page fetch.

        Args:
            company: Indeed company id such as `Google` or `Blue-Bottle-Coffee-db772533`, or an `indeed.com/cmp/` link.
        """
        return await self.get('/v1/indeed/company', {'company': company})

    async def reviews(
        self,
        *,
        company: str,
        sort_by: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> IndeedReviewsResponse:
        """Company Reviews: `GET /v1/indeed/reviews`

        company is a company id or an indeed.com/cmp/ link. Reviews come from every country, newest first unless sort_by says otherwise.

        - GET /v1/indeed/reviews?company=Google&sort_by=lowest_rating

        Response time: 1–2 s typical, 50 s limit. Page fetch.

        Args:
            company: Indeed company id such as `Google` or `Blue-Bottle-Coffee-db772533`, or an `indeed.com/cmp/` link.
            sort_by: `newest` (default), `highest_rating`, or `lowest_rating`.
            page: Page to open, 1 to 500. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/indeed/reviews', {'company': company, 'sort_by': sort_by, 'page': page, 'cursor': cursor})


class AsyncInstagram:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def post(
        self,
        *,
        shortcode: str,
    ) -> InstagramPostResponse:
        """Posts: `GET /v1/instagram/post`

        shortcode takes the code in a post's link, such as DeTUk4sDSp-, or the link itself: /p/, /reel/, and /tv/ links all work. A post that is gone, never existed, or is not public returns 404.

        - GET /v1/instagram/post?shortcode=DeTUk4sDSp-

        - GET /v1/instagram/post?shortcode=https://www.instagram.com/p/De-T1-ZiKeQ/

        Response time: 1–4 s typical, 40 s limit. Page fetch.

        Args:
            shortcode: The post's shortcode, such as `DeTUk4sDSp-`, or an instagram.com /p/, /reel/, or /tv/ link.
        """
        return await self.get('/v1/instagram/post', {'shortcode': shortcode})

    async def profile(
        self,
        *,
        username: str,
    ) -> InstagramProfileResponse:
        """Profiles: `GET /v1/instagram/profile`

        username takes a name, @name, or an instagram.com profile link. Follower and following counts are exact; the post count is as Instagram shows it, exact below 10,000 and rounded above (32K). An account that is gone or never existed returns 404.

        - GET /v1/instagram/profile?username=nasa

        - GET /v1/instagram/profile?username=@zachking

        Response time: 1–6 s typical, 40 s limit. Page fetch.

        Args:
            username: The username, such as `nasa` or `@nasa`, or an instagram.com profile link.
        """
        return await self.get('/v1/instagram/profile', {'username': username})

    async def hashtag(
        self,
        *,
        hashtag: str,
    ) -> InstagramHashtagResponse:
        """Hashtag Posts: `GET /v1/instagram/hashtag`

        hashtag takes a tag, #tag, or an instagram.com hashtag link. The response is the twelve popular reels Instagram shows for the tag, with play counts and authors; pass a shortcode to Post for likes, comments, and the date. Instagram has a public page for most tags but not all: brand names and rarely used tags often have none, and those return 404.

        - GET /v1/instagram/hashtag?hashtag=coffee

        - GET /v1/instagram/hashtag?hashtag=%23thirdwavecoffee

        Response time: 1–5 s typical, 40 s limit. Page fetch.

        Args:
            hashtag: The hashtag, such as `coffee` or `#coffee`, or an instagram.com /explore/tags/ link. Letters, digits, and underscores.
        """
        return await self.get('/v1/instagram/hashtag', {'hashtag': hashtag})

    async def posts(
        self,
        *,
        username: str,
        newer_than: str | None = None,
    ) -> InstagramPostsResponse:
        """Account Posts: `GET /v1/instagram/posts`

        username takes a name, @name, or an instagram.com profile link. Each post comes back as Post returns it: likes, comment count, caption, date, every photo and video, coauthors, tagged accounts, and its newest comments. Instagram's account page lists no more than the newest twelve posts, pinned posts first, so there is no next page. A post that fails to load is left out. An account that is gone or never existed returns 404; a private account returns its profile and no posts.

        - GET /v1/instagram/posts?username=nasa

        - GET /v1/instagram/posts?username=natgeo&newer_than=2026-11-01

        Response time: 5–18 s typical, 75 s limit. Page fetch: Instagram's profile page lists the posts without their counts, so the profile is fetched and then each post's page, all at once.

        Args:
            username: The username, such as `nasa` or `@nasa`, or an instagram.com profile link.
            newer_than: Only posts published at or after this date (`2026-11-01`, from midnight UTC) or time (`2026-11-01T09:00:00Z`). Posts uploaded more than a day before it are not loaded. A call costs the same with it.
        """
        return await self.get('/v1/instagram/posts', {'username': username, 'newer_than': newer_than})

    async def reels(
        self,
        *,
        username: str,
        newer_than: str | None = None,
    ) -> InstagramReelsResponse:
        """Account Reels: `GET /v1/instagram/reels`

        username takes a name, @name, or an instagram.com profile link. The response is the twelve newest reels on the account's reels tab, each with its play, like, and comment counts, from one page. The tab carries no captions: pass a shortcode to Post for the caption and comments, or use Account Posts. Instagram's reels tab lists no more than twelve reels, so there is no next page. An account that is gone or never existed returns 404; a private account returns no reels.

        - GET /v1/instagram/reels?username=nasa

        - GET /v1/instagram/reels?username=@zachking&newer_than=2026-11-01

        Response time: 1–4 s typical, 40 s limit. Page fetch.

        Args:
            username: The username, such as `nasa` or `@nasa`, or an instagram.com profile link.
            newer_than: Only reels created at or after this date (`2026-11-01`, from midnight UTC) or time (`2026-11-01T09:00:00Z`). It compares created_at, when the reel was uploaded, which for a scheduled reel is before it went out. A call costs the same with it.
        """
        return await self.get('/v1/instagram/reels', {'username': username, 'newer_than': newer_than})

    async def comments(
        self,
        *,
        shortcode: str,
        cursor: str | None = None,
    ) -> InstagramCommentsResponse:
        """Comments: `GET /v1/instagram/comments`

        One page of about 15 to 25 comments on a post or reel, with each comment's author, likes, and, when Instagram shows it, how many replies it has. A post with no comments returns an empty list. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/instagram/comments?shortcode=DeTUk4sDSp-

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            shortcode: A post or reel's shortcode, such as `DeTUk4sDSp-`, or its link.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/instagram/comments', {'shortcode': shortcode, 'cursor': cursor})

    async def tagged(
        self,
        *,
        username: str,
        cursor: str | None = None,
    ) -> InstagramTaggedResponse:
        """Tagged Posts: `GET /v1/instagram/tagged`

        One page of about 20 posts in which other accounts tagged this one, newest first: who posted each, its caption, counts, location, and every account tagged. The listing carries no images, so cover is null. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/instagram/tagged?username=nasa

        Response time: 2–8 s typical, 60 s limit. Page fetch.

        Args:
            username: A username such as `nasa` or `@nasa`, or a link to the profile.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/instagram/tagged', {'username': username, 'cursor': cursor})

    async def search(
        self,
        *,
        q: str,
        cursor: str | None = None,
    ) -> InstagramSearchResponse:
        """Reels Search: `GET /v1/instagram/search`

        One page of about 20 reels matching q, as Instagram's search ranks them: each reel's caption, cover, video file, plays, likes, comments, length, location, and author. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/instagram/search?q=espresso

        Response time: 6–15 s typical, 60 s limit. Page fetch.

        Args:
            q: A keyword or phrase.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/instagram/search', {'q': q, 'cursor': cursor})

    async def contact(
        self,
        *,
        username: str,
    ) -> InstagramContactResponse:
        """Contacts: `GET /v1/instagram/contact`

        username takes a name, @name, or an instagram.com profile link. contact holds the account's emails (its contact button first, then any in its bio), phone numbers, website, bio links, and whether it is a business account. An account that shows no email or phone returns contact: null, and that request is free. An account that is gone or never existed returns 404.

        - GET /v1/instagram/contact?username=bluebottle

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            username: The username, such as `bluebottle` or `@bluebottle`, or an instagram.com profile link.
        """
        return await self.get('/v1/instagram/contact', {'username': username})


class AsyncLinkedin:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def profile(
        self,
        *,
        profile: str,
    ) -> LinkedinProfileResponse:
        """Profiles: `GET /v1/linkedin/profile`

        One profile: name, headline, about, location, photo, follower and connection counts, and the badges LinkedIn shows, with every role in experience[] (a current role has end_date null), education[], skills, certifications, and languages. Skills, certifications, the badges and profile_id are often empty or null: LinkedIn does not show them on every profile. Dates are as LinkedIn prints them, such as `Feb 2014` or `2000`. A profile that does not exist returns 404 and is not charged.

        - GET /v1/linkedin/profile?profile=satyanadella

        - GET /v1/linkedin/profile?profile=https://www.linkedin.com/in/williamhgates/

        Response time: 1–6 s typical, 60 s limit. Page fetch.

        Args:
            profile: A profile URL such as `https://www.linkedin.com/in/satyanadella/`, or the id in it, `satyanadella`.
        """
        return await self.get('/v1/linkedin/profile', {'profile': profile})

    async def company(
        self,
        *,
        company: str,
    ) -> LinkedinCompanyResponse:
        """Companies: `GET /v1/linkedin/company`

        One company page: name, tagline, description, website, industry, company type, the number of members who list it as their employer and the size band it states, followers, founding year, specialities, every address with the headquarters marked, and logo. verified and funding, from Crunchbase, are often null. company_id is the id Job Search filters by.

        - GET /v1/linkedin/company?company=stripe

        - GET /v1/linkedin/company?company=https://www.linkedin.com/company/microsoft/

        Response time: 1–6 s typical, 60 s limit. Page fetch.

        Args:
            company: A company page URL such as `https://www.linkedin.com/company/stripe/`, or the name in it, `stripe`.
        """
        return await self.get('/v1/linkedin/company', {'company': company})

    async def job(
        self,
        *,
        job_id: str,
    ) -> LinkedinJobResponse:
        """Job Details: `GET /v1/linkedin/job`

        One posting: title, full description, the hiring company with its logo and LinkedIn page, location, employment type, seniority, industries, applicants, the day it was posted, and whether it still takes applications. Salary, the employer's own application page, expiry, views, benefits, the hiring team, the company's size and website, and the location split into city, state, and country are usually null.

        - GET /v1/linkedin/job?job_id=4476882191

        - GET /v1/linkedin/job?job_id=https://www.linkedin.com/jobs/view/4476882191/

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            job_id: A job id such as `4476882191`, from Job Search, or a LinkedIn job URL.
        """
        return await self.get('/v1/linkedin/job', {'job_id': job_id})

    async def jobs(
        self,
        *,
        q: str,
        location: str | None = None,
        posted: str | None = None,
        employment_type: str | None = None,
        experience_level: str | None = None,
        workplace: str | None = None,
        company_id: str | None = None,
        cursor: str | None = None,
    ) -> LinkedinJobsResponse:
        """Job Search: `GET /v1/linkedin/jobs`

        One page of 10 jobs, as LinkedIn ranks them, with title, company, location, and posting date. Filter by when it was posted, employment type, seniority, remote, hybrid or on-site, and a company's id from Companies. next_cursor, sent back as cursor, opens the next page. Job Details has the full posting.

        - GET /v1/linkedin/jobs?q=data+engineer&location=United+States

        - GET /v1/linkedin/jobs?q=nurse&location=Texas&posted=24h&employment_type=full-time

        - GET /v1/linkedin/jobs?q=engineer&company_id=2135371&workplace=remote

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            q: A job title or keywords.
            location: A city, region, or country, such as `Berlin` or `United States`. Default anywhere.
            posted: Posted within the last `24h`, `week`, or `month`. Default any time.
            employment_type: `full-time`, `part-time`, `contract`, `internship`, or `temporary`.
            experience_level: `internship`, `entry`, `associate`, `mid-senior`, `director`, or `executive`.
            workplace: `remote`, `hybrid`, or `onsite`.
            company_id: Jobs at one company: its numeric id, `company.company_id` from Companies.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/linkedin/jobs', {'q': q, 'location': location, 'posted': posted, 'employment_type': employment_type, 'experience_level': experience_level, 'workplace': workplace, 'company_id': company_id, 'cursor': cursor})

    async def posts(
        self,
        *,
        q: str,
        posted: str | None = None,
        cursor: str | None = None,
    ) -> LinkedinPostsResponse:
        """Post Search: `GET /v1/linkedin/posts`

        One page of ten posts matching q, newest first, each with its author, text, reaction and comment counts. posted narrows them to the last hour, day, week, month, or year. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/linkedin/posts?q=data+engineering

        - GET /v1/linkedin/posts?q=hiring+rust&posted=week

        Response time: 3–18 s typical, 60 s limit. Page fetch.

        Args:
            q: What to search for.
            posted: `hour`, `day`, `week`, `month`, or `year`: posts from that window only.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/linkedin/posts', {'q': q, 'posted': posted, 'cursor': cursor})

    async def company_posts(
        self,
        *,
        company: str,
        cursor: str | None = None,
    ) -> LinkedinCompanyPostsResponse:
        """Company Posts: `GET /v1/linkedin/company-posts`

        A company page's posts, newest first, ten a page, with each post's text, date, author, and reaction and comment counts. Reposts name the original author. Pages after the first leave reaction and comment counts null. A company page that does not exist returns 404 and is not charged. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/linkedin/company-posts?company=stripe

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            company: A company page URL such as `https://www.linkedin.com/company/stripe/`, or the name in it.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/linkedin/company-posts', {'company': company, 'cursor': cursor})


class AsyncReddit:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def search(
        self,
        *,
        q: str,
        subreddit: str | None = None,
        sort: str | None = None,
        time: str | None = None,
        cursor: str | None = None,
    ) -> RedditSearchResponse:
        """Search: `GET /v1/reddit/search`

        One page of posts matching q, searched as you wrote it (Reddit's spelling correction is off): about 7 across all of Reddit, 25 or more within a subreddit. sort and time order and narrow them as Reddit's own search does. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/reddit/search?q=espresso+machine

        - GET /v1/reddit/search?q=crm&sort=top&time=year

        - GET /v1/reddit/search?q=grinder&subreddit=espresso

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            q: What to search for.
            subreddit: Search one subreddit only: a name such as `espresso`, `r/espresso`, or its link.
            sort: `relevance`, `hot`, `top`, `new`, or `comments`. Default relevance.
            time: `hour`, `day`, `week`, `month`, `year`, or `all`. Default all.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/reddit/search', {'q': q, 'subreddit': subreddit, 'sort': sort, 'time': time, 'cursor': cursor})

    async def subreddit(
        self,
        *,
        subreddit: str,
        sort: str | None = None,
        time: str | None = None,
        cursor: str | None = None,
    ) -> RedditSubredditResponse:
        """Subreddit Posts: `GET /v1/reddit/subreddit`

        One page of about 25 posts from a subreddit, in the order you pick. With sort=top, time sets the window (today by default). A subreddit that does not exist returns 404 and is not charged. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/reddit/subreddit?subreddit=espresso

        - GET /v1/reddit/subreddit?subreddit=r/programming&sort=top&time=week

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            subreddit: A name such as `espresso`, `r/espresso`, or the subreddit's link.
            sort: `hot`, `new`, or `top`. Default hot.
            time: With `sort=top` only: `hour`, `day`, `week`, `month`, `year`, or `all`. Default day.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/reddit/subreddit', {'subreddit': subreddit, 'sort': sort, 'time': time, 'cursor': cursor})

    async def post(
        self,
        *,
        post: str,
    ) -> RedditPostResponse:
        """Posts: `GET /v1/reddit/post`

        One post by its id or link, with when it was posted and edited, its score and upvote ratio, its text or the link it points to, its preview image, and whether it is NSFW, locked, or archived. Its comments are the Comments endpoint.

        - GET /v1/reddit/post?post=z1c9z

        - GET /v1/reddit/post?post=https://www.reddit.com/r/IAmA/comments/z1c9z/

        Response time: 1–4 s typical, 60 s limit. Page fetch.

        Args:
            post: A post id such as `z1c9z`, or the post's link (reddit.com, old.reddit.com, or redd.it).
        """
        return await self.get('/v1/reddit/post', {'post': post})

    async def comments(
        self,
        *,
        post: str,
        cursor: str | None = None,
    ) -> RedditCommentsResponse:
        """Comments: `GET /v1/reddit/comments`

        One page of comments in thread order, as Reddit shows them: 25 on the first page, up to about 100 on each later one, each top-level comment followed by its replies. Replies Reddit folds under "more replies" are left out. parent_id names the comment a reply answers, null for a reply to the post, so the tree can be rebuilt. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/reddit/comments?post=z1c9z

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            post: A post id such as `z1c9z`, or the post's link.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/reddit/comments', {'post': post, 'cursor': cursor})


class AsyncReuters:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def search(
        self,
        *,
        section: str | None = None,
        author: str | None = None,
    ) -> ReutersSearchResponse:
        """Headlines: `GET /v1/reuters/search`

        section is a path such as world or business/finance. author is a reuters.com/authors/ slug. Send one, not both. A listing is one page, so there is no page or cursor.

        - GET /v1/reuters/search

        - GET /v1/reuters/search?section=business/finance

        - GET /v1/reuters/search?author=gram-slattery

        Response time: 1–2 s typical, 50 s limit. Page fetch.

        Args:
            section: Path under reuters.com: `world` (default), `business`, `business/finance`, `markets`, `technology`, `sports`, … Mutually exclusive with `author`.
            author: `reuters.com/authors/` slug. Mutually exclusive with `section`.
        """
        return await self.get('/v1/reuters/search', {'section': section, 'author': author})

    async def article(
        self,
        *,
        url: str,
    ) -> ReutersArticleResponse:
        """Articles: `GET /v1/reuters/article`

        url must be a reuters.com story link, usually taken from a listing.

        - GET /v1/reuters/article?url=

        - Read article.paragraphs, access, tags, and image.

        Response time: 1–3 s typical, 50 s limit. Page fetch.

        Args:
            url: Article URL, usually a `url` from a search result on this API.
        """
        return await self.get('/v1/reuters/article', {'url': url})


class AsyncTiktok:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def video(
        self,
        *,
        video_id: str,
    ) -> TiktokVideoResponse:
        """Videos: `GET /v1/tiktok/video`

        video_id takes the post id or a tiktok.com/@user/video/ or /photo/ link. Share links (vm.tiktok.com, tiktok.com/t/) hide the id: open one and pass the address it lands on. Counts are as the post page shows them, which rounds large numbers (35,200 likes). A post that is gone or never existed returns 404.

        - GET /v1/tiktok/video?video_id=6718335390845095173

        - GET /v1/tiktok/video?video_id=https://www.tiktok.com/@nasa/photo/7666116075708239117

        Response time: 1–4 s typical, 40 s limit. Page fetch.

        Args:
            video_id: The post id, such as `6718335390845095173`, or a tiktok.com/@user/video/ or /photo/ link.
        """
        return await self.get('/v1/tiktok/video', {'video_id': video_id})

    async def profile(
        self,
        *,
        username: str,
    ) -> TiktokProfileResponse:
        """Profiles: `GET /v1/tiktok/profile`

        username takes a name, @name, or a tiktok.com/@name link. Counts are exact. The account’s posts are the Videos endpoint. An account that is gone, banned, or never existed returns 404.

        - GET /v1/tiktok/profile?username=nasa

        - GET /v1/tiktok/profile?username=@duolingo

        Response time: 1–7 s typical, 40 s limit. Page fetch.

        Args:
            username: The username, such as `nasa` or `@nasa`, or a tiktok.com/@name link.
        """
        return await self.get('/v1/tiktok/profile', {'username': username})

    async def videos(
        self,
        *,
        username: str,
        newer_than: str | None = None,
    ) -> TiktokVideosResponse:
        """Profile Videos: `GET /v1/tiktok/videos`

        username takes a name, @name, or a tiktok.com/@name link. One request returns the account’s posts, newest first: all of a small account’s, about the 100 most recent of a large one. A pinned post stands at its own date. It takes 10 to 25 seconds, because the posts are read a few at a time; newer_than with a recent date makes it faster. There is no next page. A private account returns its profile and no posts.

        - GET /v1/tiktok/videos?username=nasa

        - GET /v1/tiktok/videos?username=https://www.tiktok.com/@duolingo

        Response time: 10–25 s typical, 60 s limit. Page fetch: TikTok lists an account's posts fifteen at a time, so up to seven pages of them are read one after another.

        Args:
            username: The username, such as `nasa` or `@nasa`, or a tiktok.com/@name link.
            newer_than: Only posts published at or after this date (`2026-11-01`, from midnight UTC) or time (`2026-11-01T09:00:00Z`). The more recent it is, the faster the answer. A call costs the same with it.
        """
        return await self.get('/v1/tiktok/videos', {'username': username, 'newer_than': newer_than})

    async def hashtag(
        self,
        *,
        hashtag: str,
    ) -> TiktokHashtagResponse:
        """Hashtag Videos: `GET /v1/tiktok/hashtag`

        hashtag takes a name, #name, or a tiktok.com/tag/ link. One request returns the posts TikTok shows on the hashtag page: about 100 to 120, in TikTok’s own order, which favours popular posts. It takes 5 to 15 seconds. There is no next page. A hashtag nobody has used returns 404.

        - GET /v1/tiktok/hashtag?hashtag=espresso

        - GET /v1/tiktok/hashtag?hashtag=%23booktok

        Response time: 4–15 s typical, 60 s limit. Page fetch: The hashtag's counts are read first, then four pages of its posts at once.

        Args:
            hashtag: The hashtag’s name, such as `espresso` or `#espresso`, or a tiktok.com/tag/ link.
        """
        return await self.get('/v1/tiktok/hashtag', {'hashtag': hashtag})

    async def search(
        self,
        *,
        q: str,
        sort: str | None = None,
        cursor: str | None = None,
    ) -> TiktokSearchResponse:
        """Search: `GET /v1/tiktok/search`

        One page of 20 to 30 videos matching q, by relevance, most liked, or newest. Each video is shaped as a Video result: its description, counts, cover, sound, and author. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/tiktok/search?q=espresso

        - GET /v1/tiktok/search?q=espresso&sort=date

        Response time: 1–6 s typical, 60 s limit. Page fetch.

        Args:
            q: A keyword or phrase.
            sort: `relevance`, `likes`, or `date`. Default relevance.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/tiktok/search', {'q': q, 'sort': sort, 'cursor': cursor})

    async def comments(
        self,
        *,
        video_id: str,
        cursor: str | None = None,
    ) -> TiktokCommentsResponse:
        """Comments: `GET /v1/tiktok/comments`

        One page of about 50 comments on a video, with each comment's author, likes, and how many replies it has. A video with no comments returns an empty list. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/tiktok/comments?video_id=6718335390845095173

        Response time: 1–8 s typical, 60 s limit. Page fetch.

        Args:
            video_id: A post id such as `6718335390845095173`, or a link to the post.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/tiktok/comments', {'video_id': video_id, 'cursor': cursor})


class AsyncTrustpilot:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def reviews(
        self,
        *,
        domain: str,
        stars: str | None = None,
        language: str | None = None,
        sort: str | None = None,
        date: str | None = None,
        verified: bool | None = None,
        replies: bool | None = None,
        q: str | None = None,
        topic: str | None = None,
        newer_than: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> TrustpilotReviewsResponse:
        """Reviews: `GET /v1/trustpilot/reviews`

        Public Trustpilot profile only. Anonymous listings stop at page 10. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/trustpilot/reviews?domain=stripe.com

        - GET /v1/trustpilot/reviews?domain=stripe.com&stars=1,2&language=all&sort=recency

        - Anonymous review lists stop at page 10. Pass language=all for every language Trustpilot lists.

        Response time: 7–30 s typical, 45 s limit. Browser render: Trustpilot blocks plain requests, so a browser opens the first page; the pages after it come in a second or two.

        Args:
            domain: Public hostname, with or without `https://`. IPs and localhost are rejected.
            stars: Star filter, 1 through 5. Accepts `5`, `1,2`, or repeated `stars=1&stars=2`.
            language: ISO 639-1/3 code, or `all`. `.com` defaults to English unless `all` is set.
            sort: `recency` (Trustpilot default) or `relevance`.
            date: `last30days`, `last3months`, `last6months`, or `last12months`.
            verified: `true` to keep verified reviews only.
            replies: `true` to keep reviews with a company reply.
            q: Keyword to search the reviews for (Trustpilot's `search=`).
            topic: Trustpilot topic id, e.g. `customer_service`.
            newer_than: Only reviews published at or after this date (`2026-11-01`, from midnight UTC) or time (`2026-11-01T09:00:00Z`). Paging stops once a page reaches older ones (next_cursor is null), unless sort=relevance, which is not by date. A call costs the same with it.
            page: Page to open, 1 to 10. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/trustpilot/reviews', {'domain': domain, 'stars': stars, 'language': language, 'sort': sort, 'date': date, 'verified': verified, 'replies': replies, 'q': q, 'topic': topic, 'newer_than': newer_than, 'page': page, 'cursor': cursor})

    async def search(
        self,
        *,
        q: str,
        claimed: bool | None = None,
        min_trust_score: float | str | None = None,
        min_reviews: float | str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> TrustpilotSearchResponse:
        """Business Search: `GET /v1/trustpilot/search`

        One Trustpilot search page per call. Search country is echoed and does not filter.

        - GET /v1/trustpilot/search?q=bank&claimed=true&min_trust_score=4.0

        Response time: 7–30 s typical, 45 s limit. Browser render: Trustpilot blocks plain requests, so a browser opens the page.

        Args:
            q: Business name or domain fragment Trustpilot search accepts.
            claimed: `true` to keep claimed profiles.
            min_trust_score: `3.0`, `4.0`, or `4.5`. A bare `4` becomes `4.0`.
            min_reviews: `100`, `250`, or `500`. Other values are ignored by Trustpilot.
            page: Page to open, 1 to 100. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/trustpilot/search', {'q': q, 'claimed': claimed, 'min_trust_score': min_trust_score, 'min_reviews': min_reviews, 'page': page, 'cursor': cursor})

    async def categories(
        self,
        *,
        category: str,
        country: str | None = None,
        sort: str | None = None,
        claimed: bool | None = None,
        min_trust_score: float | str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> TrustpilotCategoriesResponse:
        """Category Rankings: `GET /v1/trustpilot/categories`

        Category country filters. Trustpilot caps the listing around 10,000 hits.

        - GET /v1/trustpilot/categories?category=bank&country=GB&claimed=true&sort=latest_review

        Response time: 7–30 s typical, 45 s limit. Browser render: Trustpilot blocks plain requests, so a browser opens the page.

        Args:
            category: Trustpilot category id, e.g. `bank`.
            country: ISO-2. `UK` is accepted as `GB`.
            sort: `recommended` (default), `latest_review`, or `reviews_count`.
            claimed: `true` to keep claimed profiles.
            min_trust_score: `3.0`, `4.0`, or `4.5`.
            page: Page to open, 1 to 500. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/trustpilot/categories', {'category': category, 'country': country, 'sort': sort, 'claimed': claimed, 'min_trust_score': min_trust_score, 'page': page, 'cursor': cursor})


class AsyncTwitter:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def search(
        self,
        *,
        q: str,
        sort: str | None = None,
        media: str | None = None,
        cursor: str | None = None,
    ) -> TwitterSearchResponse:
        """Search: `GET /v1/twitter/search`

        One page of about 20 posts matching q. q takes X's own search operators (from:NASA, lang:en, since:2026-01-01, -filter:replies). sort picks latest or top; media keeps photos or videos only. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/twitter/search?q=espresso

        - GET /v1/twitter/search?q=from:NASA%20moon&sort=top

        Response time: 2–20 s typical, 60 s limit. Page fetch.

        Args:
            q: What to search for; X's search operators work.
            sort: `latest` or `top`. Default latest.
            media: `photos` or `videos`: posts with that media only.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/twitter/search', {'q': q, 'sort': sort, 'media': media, 'cursor': cursor})

    async def profile(
        self,
        *,
        username: str,
    ) -> TwitterProfileResponse:
        """Profiles: `GET /v1/twitter/profile`

        One account by its username or link: its name, bio, location, website, pictures, join date, follower, following, post, and media counts, whether it is verified or private, and its pinned posts.

        - GET /v1/twitter/profile?username=NASA

        Response time: 1–3 s typical, 60 s limit. Page fetch.

        Args:
            username: A username such as `NASA`, `@NASA`, or a link to the account.
        """
        return await self.get('/v1/twitter/profile', {'username': username})

    async def posts(
        self,
        *,
        username: str,
        replies: bool | None = None,
        cursor: str | None = None,
    ) -> TwitterPostsResponse:
        """Account Posts: `GET /v1/twitter/posts`

        One page of about 20 of an account's posts, newest first, pinned posts marked. replies=true adds its replies to others, as its Replies tab shows them. A protected account returns an empty list. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/twitter/posts?username=NASA

        - GET /v1/twitter/posts?username=NASA&replies=true

        Response time: 1–4 s typical, 60 s limit. Page fetch.

        Args:
            username: A username such as `NASA`, `@NASA`, or a link to the account.
            replies: `true` to include its replies to others. Default false.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/twitter/posts', {'username': username, 'replies': replies, 'cursor': cursor})

    async def post(
        self,
        *,
        post: str,
    ) -> TwitterPostResponse:
        """Posts: `GET /v1/twitter/post`

        One post by its id or link, with its author, text, language, photos and video files, and every count X shows. Its replies are the Replies endpoint.

        - GET /v1/twitter/post?post=2129651839171780983

        - GET /v1/twitter/post?post=https://x.com/NASA/status/2129651839171780983

        Response time: 1–3 s typical, 60 s limit. Page fetch.

        Args:
            post: A post id such as `2129651839171780983`, or the post's link (x.com or twitter.com).
        """
        return await self.get('/v1/twitter/post', {'post': post})

    async def replies(
        self,
        *,
        post: str,
        cursor: str | None = None,
    ) -> TwitterRepliesResponse:
        """Replies: `GET /v1/twitter/replies`

        One page of 20 to 40 replies to a post, in the order X shows them, each a post of its own with its author and counts. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/twitter/replies?post=2129651839171780983

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            post: A post id such as `2129651839171780983`, or the post's link (x.com or twitter.com).
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/twitter/replies', {'post': post, 'cursor': cursor})

    async def followers(
        self,
        *,
        username: str,
        cursor: str | None = None,
    ) -> TwitterFollowersResponse:
        """Followers: `GET /v1/twitter/followers`

        One page of about 70 accounts following this one, most recent followers first, each with its bio, location, and counts. A protected account returns an empty list. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/twitter/followers?username=NASA

        Response time: 1–6 s typical, 60 s limit. Page fetch.

        Args:
            username: A username such as `NASA`, `@NASA`, or a link to the account.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/twitter/followers', {'username': username, 'cursor': cursor})

    async def following(
        self,
        *,
        username: str,
        cursor: str | None = None,
    ) -> TwitterFollowingResponse:
        """Following: `GET /v1/twitter/following`

        One page of about 70 accounts this one follows, most recently followed first, each with its bio, location, and counts. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/twitter/following?username=NASA

        Response time: 1–6 s typical, 60 s limit. Page fetch.

        Args:
            username: A username such as `NASA`, `@NASA`, or a link to the account.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/twitter/following', {'username': username, 'cursor': cursor})

    async def users(
        self,
        *,
        q: str,
        cursor: str | None = None,
    ) -> TwitterUsersResponse:
        """Account Search: `GET /v1/twitter/users`

        One page of about 20 accounts matching q, as X's People search ranks them. Counts are null where X's search does not show them; Profiles has them all. next_cursor, sent back as cursor, opens the next page.

        - GET /v1/twitter/users?q=nasa

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            q: A name or keyword.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/twitter/users', {'q': q, 'cursor': cursor})


class AsyncYoutube:
    def __init__(self, get: Callable[..., Awaitable[Any]]) -> None:
        self.get = get

    async def search(
        self,
        *,
        q: str,
        type: str | None = None,
        sort_by: str | None = None,
        upload_date: str | None = None,
        duration: str | None = None,
        cursor: str | None = None,
    ) -> YoutubeSearchResponse:
        """Video Search: `GET /v1/youtube/search`

        One page of YouTube search results, about 20 at a time, with the filters of YouTube’s own filter menu. type picks videos (the default), channels, playlists, or all, which mixes them as YouTube’s own results page does. sort_by orders by relevance or popularity; upload_date and duration narrow the videos. next_cursor, sent back as cursor, opens the next page with the same filters.

        - GET /v1/youtube/search?q=python+tutorial

        - GET /v1/youtube/search?q=espresso&type=channel

        - GET /v1/youtube/search?q=crm+tutorial&upload_date=week&duration=long&sort_by=popularity

        - YouTube no longer sorts by upload date or rating, so neither is offered. For the newest videos, set upload_date to today or week.

        Response time: 1–6 s typical, 40 s limit. Page fetch.

        Args:
            q: The search, as typed into YouTube.
            type: `video`, `channel`, `playlist`, or `all`. Default `video`.
            sort_by: `relevance` (the default) or `popularity`, most viewed first.
            upload_date: Only videos uploaded `today`, this `week`, this `month`, or this `year`. Needs type `video` or `all`.
            duration: `short` (under 3 minutes), `medium` (3 to 20 minutes), or `long` (over 20 minutes). Needs type `video` or `all`.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/youtube/search', {'q': q, 'type': type, 'sort_by': sort_by, 'upload_date': upload_date, 'duration': duration, 'cursor': cursor})

    async def video(
        self,
        *,
        video_id: str,
    ) -> YoutubeVideoResponse:
        """Video Details: `GET /v1/youtube/video`

        A public video’s title, description, length, views, likes, publish time, category, keywords, and channel with its subscriber count. video_id takes an id or any YouTube link to the video.

        - GET /v1/youtube/video?video_id=aircAruvnKk

        Response time: 1–4 s typical, 40 s limit. Page fetch.

        Args:
            video_id: The 11-character id, such as `dQw4w9WgXcQ`, or a watch, shorts, embed, live, or youtu.be link.
        """
        return await self.get('/v1/youtube/video', {'video_id': video_id})

    async def channel(
        self,
        *,
        channel: str,
        newer_than: str | None = None,
        cursor: str | None = None,
    ) -> YoutubeChannelResponse:
        """Channel Videos: `GET /v1/youtube/channel`

        The channel’s name, handle, description, subscribers, and video count, with its videos 30 at a time, newest first. channel takes an @handle, a channel id starting with UC, or a link to the channel. next_cursor opens the next 30 videos; a continued page carries videos only, with channel null.

        - GET /v1/youtube/channel?channel=@3blue1brown

        - GET /v1/youtube/channel?channel=UCYO_jab_esuFRV4b17AJtAw

        Response time: 1–4 s typical, 40 s limit. Page fetch.

        Args:
            channel: An @handle such as `@nasa`, a channel id starting with `UC`, or a link to the channel.
            newer_than: Only videos published at or after this date (`2026-11-01`, from midnight UTC) or time (`2026-11-01T09:00:00Z`). published_at is counted back from the age YouTube prints ("3 weeks ago"), so the cut is as fine as published_precision. Paging stops once a page reaches older ones (next_cursor is null), so a pull of what is new since your last run ends by itself. A call costs the same with it.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/youtube/channel', {'channel': channel, 'newer_than': newer_than, 'cursor': cursor})

    async def comments(
        self,
        *,
        video_id: str,
        sort_by: str | None = None,
        cursor: str | None = None,
    ) -> YoutubeCommentsResponse:
        """Comments: `GET /v1/youtube/comments`

        Top-level comments on a public video, 20 at a time, by YouTube’s top order or newest first. Each carries its text, likes, reply count, and author. next_cursor opens the next 20. A video with comments turned off returns 404.

        - GET /v1/youtube/comments?video_id=aircAruvnKk

        - GET /v1/youtube/comments?video_id=aircAruvnKk&sort_by=newest

        Response time: 1–15 s typical, 40 s limit. Page fetch.

        Args:
            video_id: The 11-character id, such as `dQw4w9WgXcQ`, or a watch, shorts, embed, live, or youtu.be link.
            sort_by: `top` or `newest`. Default `top`.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/youtube/comments', {'video_id': video_id, 'sort_by': sort_by, 'cursor': cursor})

    async def transcript(
        self,
        *,
        video_id: str,
        language: str | None = None,
    ) -> YoutubeTranscriptResponse:
        """Transcripts: `GET /v1/youtube/transcript`

        video_id takes an 11-character id or any watch, shorts, embed, live, or youtu.be link. Without language, English is returned when the video has it, else its first uploaded track. A language such as pt matches a regional track such as pt-BR.

        - GET /v1/youtube/transcript?video_id=jNQXAC9IVRw

        - GET /v1/youtube/transcript?video_id=https://youtu.be/aircAruvnKk&language=es

        Response time: 1–10 s typical, 50 s limit. Page fetch.

        Args:
            video_id: The 11-character id, such as `dQw4w9WgXcQ`, or a watch, shorts, embed, live, or youtu.be link.
            language: Caption language code, such as `en`, `de`, or `pt-BR`. `pt` also matches `pt-BR`. Default: English, else the first uploaded track.
        """
        return await self.get('/v1/youtube/transcript', {'video_id': video_id, 'language': language})


class AsyncEndpoints:
    """One method per endpoint, named after its path."""

    def __init__(self) -> None:
        self.amazon = AsyncAmazon(self.get)
        self.ap = AsyncAp(self.get)
        self.bloomberg = AsyncBloomberg(self.get)
        self.facebook = AsyncFacebook(self.get)
        self.glassdoor = AsyncGlassdoor(self.get)
        self.google_ads = AsyncGoogleAds(self.get)
        self.google_maps = AsyncGoogleMaps(self.get)
        self.indeed = AsyncIndeed(self.get)
        self.instagram = AsyncInstagram(self.get)
        self.linkedin = AsyncLinkedin(self.get)
        self.reddit = AsyncReddit(self.get)
        self.reuters = AsyncReuters(self.get)
        self.tiktok = AsyncTiktok(self.get)
        self.trustpilot = AsyncTrustpilot(self.get)
        self.twitter = AsyncTwitter(self.get)
        self.youtube = AsyncYoutube(self.get)

    async def get(self, path: str, params: Mapping[str, Any] | None = None) -> Any:
        raise NotImplementedError

    async def contacts(
        self,
        *,
        domain: str,
        pages: int | None = None,
        match_email_domain: bool | None = None,
    ) -> ContactsResponse:
        """Website Contacts: `GET /v1/contacts`

        The company's own website, read live. The home page first, then up to seven pages it links to on the same site, contact and imprint pages first. Every email, phone, profile, and address lists the pages it came from. Nothing is guessed: an address that is not on the site is not returned.

        - GET /v1/contacts?domain=stripe.com

        - GET /v1/contacts?domain=https://www.gitlab.com/&pages=3&match_email_domain=true

        - One website is one item, whatever it publishes. A site that does not load is not charged.

        Response time: 1–4 s typical, 45 s limit. Page fetch.

        Args:
            domain: The site, as `stripe.com` or a full URL; the path is ignored. Public hostnames only: IP addresses and localhost are rejected.
            pages: Pages to read at most, the home page included. 1 to 8, default 5.
            match_email_domain: `true` to keep only emails on the site's own domain. Default `false`.
        """
        return await self.get('/v1/contacts', {'domain': domain, 'pages': pages, 'match_email_domain': match_email_domain})

    async def domain(
        self,
        *,
        domain: str,
    ) -> DomainResponse:
        """Domain Profile: `GET /v1/domain`

        Runs live DNS lookups (A, AAAA, MX, NS, TXT SPF/DMARC), queries official RDAP registration data, and inspects the site's headers, homepage signatures, robots.txt, sitemap.xml, and llms.txt. Built for B2B lead enrichment, security triage, and AI research agents.

        - GET /v1/domain?domain=vercel.com

        - GET /v1/domain?domain=https://linear.app

        Response time: 1–3 s typical, 25 s limit. Page fetch.

        Args:
            domain: Public domain or website URL, such as `stripe.com` or `https://stripe.com`.
        """
        return await self.get('/v1/domain', {'domain': domain})

    async def google_ai_mode(
        self,
        *,
        q: str,
        country: str | None = None,
    ) -> GoogleAiModeResponse:
        """Answers: `GET /v1/google-ai-mode`

        Asks the question in Google's AI Mode tab. Product cards, a product's name linked to some page that mentions it, are not counted as sources.

        - GET /v1/google-ai-mode?q=best project management software for small teams

        - GET /v1/google-ai-mode?q=best crm for startups&country=gb

        Response time: 10–40 s typical, 85 s limit. Live AI answer: AI Mode writes its answer after the page loads; the request waits until its text stops growing.

        Args:
            q: The question, as a person would type it, up to 500 characters.
            country: Two-letter country code the question is asked from, such as `us` or `gb`. Defaults to `us`.
        """
        return await self.get('/v1/google-ai-mode', {'q': q, 'country': country})

    async def google_ai_overview(
        self,
        *,
        q: str,
        country: str | None = None,
    ) -> GoogleAiOverviewResponse:
        """AI Overviews: `GET /v1/google-ai-overview`

        Searches Google and reads the AI Overview above the results, the part behind Show more included. Google shows one on some searches only, so answer is null on the rest; that is a successful, billed request. Product cards are not counted as sources.

        - GET /v1/google-ai-overview?q=best project management software for small teams

        - GET /v1/google-ai-overview?q=best crm for startups&country=gb

        Response time: 10–35 s typical, 75 s limit. Live AI answer: The AI Overview is written into the results page after it loads; the request waits until its text stops growing.

        Args:
            q: The question, as a person would type it, up to 500 characters.
            country: Two-letter country code the question is asked from, such as `us` or `gb`. Defaults to `us`.
        """
        return await self.get('/v1/google-ai-overview', {'q': q, 'country': country})

    async def google_news(
        self,
        *,
        q: str | None = None,
        when: str | None = None,
        topic: str | None = None,
        topic_token: str | None = None,
        section_token: str | None = None,
        story_token: str | None = None,
        publication_token: str | None = None,
        location: str | None = None,
        language: str | None = None,
        country: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> GoogleNewsResponse:
        """Articles: `GET /v1/google-news`

        A listing is one page. Keyword search reads up to 10 pages of about 10 results: next_cursor, sent back as cursor, opens the next one. Results carry the publisher url and google_url.

        - GET /v1/google-news

        - GET /v1/google-news?topic=WORLD&country=us

        - GET /v1/google-news?q=inflation&when=1h

        - GET /v1/google-news?q=inflation&when=1h&page=2

        - With q: Google Search's News tab. Otherwise news.google.com, in order story_token, publication_token, topic_token, location, topic, else /home.

        Response time: 4–19 s typical, 60 s limit. Page fetch.

        Args:
            q: Search query, run on Google Search's News tab. Omit for home, `topic`, or token listings.
            when: With `q`: `1h`, `1d`, `7d`, or `1y`.
            topic: `HEADLINES`, `WORLD`, `NATION`, `BUSINESS`, `TECHNOLOGY`, `ENTERTAINMENT`, `SPORTS`, `SCIENCE`, or `HEALTH`.
            topic_token: Google News `/topics/<token>` from the listing.
            section_token: Needs `topic_token` or `publication_token`.
            story_token: Full Coverage cluster from `results[].story.story_token`.
            publication_token: Publisher page from `results[].source.publication_token`.
            location: Geo section slug, e.g. `New York`.
            language: ISO 639-1. Default `en`. Edition language.
            country: ISO 3166-1 alpha-2. Default `us`. Edition country.
            page: With `q` only, about 10 results a page; a listing is one page. Page to open, 1 to 10. Default 1. Send `page` or `cursor`, not both.
            cursor: With `q` only, about 10 results a page; a listing is one page. `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/google-news', {'q': q, 'when': when, 'topic': topic, 'topic_token': topic_token, 'section_token': section_token, 'story_token': story_token, 'publication_token': publication_token, 'location': location, 'language': language, 'country': country, 'page': page, 'cursor': cursor})

    async def google_search(
        self,
        *,
        q: str,
        language: str | None = None,
        country: str | None = None,
        when: str | None = None,
        from_: str | None = None,
        to: str | None = None,
        page: int | None = None,
        cursor: str | None = None,
    ) -> GoogleSearchResponse:
        """Search Results: `GET /v1/google-search`

        One Google results page per request. Organic hits come with real destination URLs, source, date, and sitelinks. Page size is 10 organic results. next_cursor, sent back as cursor, opens the next 10 hits; page opens one directly (page 10 is start=90).

        - GET /v1/google-search

        - q is required. language is the interface language; country sets where the search is made from (default us).

        - page is 1 to 10, default 1. Each page is one request.

        Response time: 6–21 s typical, 60 s limit. Page fetch.

        Args:
            q: Search query. Supports operators such as `site:`.
            language: ISO 639-1 interface language. Default `en`.
            country: ISO 3166-1 alpha-2 country the search is made from. Default `us`.
            when: Google's time filter: `1h`, `1d`, `7d`, `1m`, or `1y` for results from the past hour, day, week, month, or year.
            from_: Start of a custom date range, `YYYY-MM-DD`. Send from, to, or both, instead of when.
            to: End of a custom date range, `YYYY-MM-DD`.
            page: Page to open, 1 to 10. Default 1. Send `page` or `cursor`, not both.
            cursor: `next_cursor` from the previous response. Send it with the same other parameters.
        """
        return await self.get('/v1/google-search', {'q': q, 'language': language, 'country': country, 'when': when, 'from': from_, 'to': to, 'page': page, 'cursor': cursor})

    async def google_trends(
        self,
        *,
        q: str,
        geo: str | None = None,
        date: str | None = None,
        search_type: str | None = None,
        category: int | None = None,
    ) -> GoogleTrendsResponse:
        """Trends Reports: `GET /v1/google-trends`

        One Trends report per request, as the explore page draws it. Several keywords are compared on one scale, as Trends compares them. Values are relative (0 to 100), not search volumes.

        - GET /v1/google-trends

        - q is required: one keyword, or up to five separated by commas.

        - geo is a country or region code (US, US-CA); leave it out for worldwide. date is one of Trends' ranges (default today 12-m) or two dates.

        - A keyword with too little data returns interest_over_time null, and the call is not charged.

        Response time: 3–10 s typical, 60 s limit. Page fetch: The charts come from Trends' own API: one call lists them, then every chart is fetched at once. Trends refuses calls from one address often, and a refused call is sent again from another.

        Args:
            q: One to five keywords, separated by commas, each 100 characters at most.
            geo: ISO 3166 country (`US`) or region (`US-CA`). Default worldwide.
            date: `now 1-H`, `now 4-H`, `now 1-d`, `now 7-d`, `today 1-m`, `today 3-m`, `today 12-m`, `today 5-y`, `all`, or two dates such as `2024-01-01 2024-12-31` (from 2004). Default `today 12-m`.
            search_type: `web`, `images`, `news`, `shopping`, or `youtube`. Default `web`.
            category: A Trends category id, the `cat` in a trends.google.com explore link, such as `71` (Food & Drink) or `18` (Shopping). Interest is then counted within that category, which tells apart meanings of one word (apple the fruit, Apple the company). Default: every category.
        """
        return await self.get('/v1/google-trends', {'q': q, 'geo': geo, 'date': date, 'search_type': search_type, 'category': category})

    async def map(
        self,
        *,
        url: str,
        search: str | None = None,
        max_urls: float | str | None = None,
        include_subdomains: bool | None = None,
    ) -> MapResponse:
        """Site URLs: `GET /v1/map`

        Fetches robots.txt, follows sitemap indexes (up to 8 XML sitemaps), reads llms.txt, and extracts links from the starting page—all over plain HTTP with zero browser overhead. Static assets (images, CSS, JS, fonts) are filtered out automatically. Use search to narrow the list to docs, pricing, or product pages before calling /v1/scrape.

        - GET /v1/map?url=https://clair.im

        - GET /v1/map?url=stripe.com&search=pricing&max_urls=50

        - GET /v1/map?url=https://example.com&include_subdomains=true

        Response time: 1–4 s typical, 30 s limit. Page fetch.

        Args:
            url: The website domain or starting URL, such as `https://example.com` or `example.com`. Public hostnames only.
            search: Case-insensitive keyword filter applied to discovered URLs (space-separated tokens must all appear in the URL).
            max_urls: Maximum number of URLs to return (`1` to `1000`). Default `200`.
            include_subdomains: `true` to keep URLs on subdomains of the target domain (e.g. `docs.example.com`). Default `false`.
        """
        return await self.get('/v1/map', {'url': url, 'search': search, 'max_urls': max_urls, 'include_subdomains': include_subdomains})

    async def scrape(
        self,
        *,
        url: str,
        render: bool | None = None,
        format: str | None = None,
        include_links: bool | None = None,
        max_chars: float | str | None = None,
        country: str | None = None,
        session: str | None = None,
        wait_for: str | None = None,
        wait_ms: float | str | None = None,
        actions: Sequence[Mapping[str, Any]] | None = None,
    ) -> ScrapeResponse:
        """Web Pages: `GET /v1/scrape`

        http and https URLs on public hostnames. A direct fetch first, then unblocking networks that get past bot checks, then a browser as the last resort; render=true goes straight to the browser. format=markdown or format=text returns the main content only, with absolute links; every format costs the same. country, session, wait_for, wait_ms and actions say where the page is loaded from, as whom, and what is done on it first; the last three load it in a browser, at the render rate. rendered says whether a browser loaded the page; status is the code the page answered with.

        - GET /v1/scrape?url=https://news.ycombinator.com/

        - GET /v1/scrape?url=https://react.dev/&render=true

        - GET /v1/scrape?url=https://en.wikipedia.org/wiki/Web_scraping&format=markdown

        - GET /v1/scrape?url=https://www.ikea.com/de/de/&country=de

        - GET /v1/scrape?url=https://example.com/products&actions=[{"type":"click","selector":"#load-more"},{"type":"wait_for","selector":".product:nth-child(40)"}]

        - A session is opened by its first call and forgotten 10 minutes after the last page it was served. Send its calls one after another: of two at once, the later to finish leaves its cookies.

        - When a step cannot be done, the call answers 422 action_failed naming the step, and is not charged.

        - status is the target page’s own status, so a 404 page comes back as a 200 response with status 404.

        Response time: 1–5 s typical, 60 s limit. Page fetch.

        Args:
            url: The page, with `http://` or `https://`. Public hostnames only: IP addresses, localhost, custom ports, and URLs with a username or password are rejected.
            render: `true` to load the page in a browser first, for content built in JavaScript. Billed at the render rate. Default `false`.
            format: `html` (default) for the whole page, `markdown` for its main content as markdown, or `text` for its main content as plain text. Markdown and text leave out scripts, styles, menus, headers and footers, and make links absolute. Same price for each.
            include_links: `true` to also return `page.links[]`, the deduplicated absolute HTTP(S) links found on the page (up to 500). Default `false`.
            max_chars: Cap the returned content length (`200` to `500000` characters) at a paragraph or word boundary so AI agents stay inside their context budget. Sets `page.truncated: true` when shortened.
            country: Load the page from an IP in this country, a two-letter code such as `de`. Same price. Left out, the page is loaded from the United States.
            session: A name of your choosing, such as `cart-1` (up to 64 letters, digits, `-` and `_`). Calls with the same name load their pages as one visitor: the same IP, with the cookies the sites set so far, with or without a browser. Kept for 10 minutes after its last page. Its country is set by its first call.
            wait_for: Read the page once an element is on it, given as a CSS selector such as `#results`; waits up to 10 seconds. Loads the page in a browser, at the render rate.
            wait_ms: Wait this long before the page is read, `100` to `10000` milliseconds. Loads the page in a browser, at the render rate.
            actions: Steps to do on the page before it is read: a JSON list of up to 20, URL-encoded, such as `[{"type":"click","selector":"#load-more"}]`. Types: `click` {selector}, `fill` {selector, value}, `select` {selector, value}, `press` {key: Enter, Tab, Escape, an arrow, PageUp, PageDown, Home or End}, `scroll` {to: bottom or top, or selector}, `wait` {ms}, `wait_for` {selector}. After each step the page gets time to answer. Password fields are never filled. Loads the page in a browser, at the render rate.
        """
        return await self.get('/v1/scrape', {'url': url, 'render': render, 'format': format, 'include_links': include_links, 'max_chars': max_chars, 'country': country, 'session': session, 'wait_for': wait_for, 'wait_ms': wait_ms, 'actions': actions})

    async def screenshot(
        self,
        *,
        url: str,
        format: str | None = None,
        width: float | str | None = None,
        height: float | str | None = None,
        full_page: bool | None = None,
        dark_mode: bool | None = None,
        delay_ms: float | str | None = None,
    ) -> ScreenshotResponse:
        """Page Screenshot & PDF: `GET /v1/screenshot`

        Opens the page in headless Chromium with images, stylesheets, and web fonts enabled while blocking third-party ad and analytics trackers. Returns the capture as base64 alongside final_url, HTTP status, title, dimensions, and byte size. When called through Clair's remote MCP server, PNG and JPEG captures are returned directly as MCP image content blocks.

        - GET /v1/screenshot?url=https://linear.app/

        - GET /v1/screenshot?url=https://stripe.com/pricing&format=jpeg&full_page=true

        - GET /v1/screenshot?url=https://clair.im/pricing&format=pdf&dark_mode=true

        Response time: 3–9 s typical, 45 s limit. Browser render: Headless Chromium renders the page with images, styles, and web fonts before capturing a PNG, JPEG, or PDF.

        Args:
            url: The page to capture, with `http://` or `https://`. Public hostnames only.
            format: Output format: `png` (default), `jpeg`, or `pdf`.
            width: Viewport width in pixels (`320` to `1920`). Default `1280`.
            height: Viewport height in pixels (`320` to `1440`). Default `800`.
            full_page: `true` to capture the full scrollable page height (for `png` and `jpeg`). Default `false`.
            dark_mode: `true` to emulate `prefers-color-scheme: dark`. Default `false`.
            delay_ms: Extra milliseconds to wait after load before capturing (`0` to `5000`). Default `0`.
        """
        return await self.get('/v1/screenshot', {'url': url, 'format': format, 'width': width, 'height': height, 'full_page': full_page, 'dark_mode': dark_mode, 'delay_ms': delay_ms})
