# eBay Scraper API

Scrape eBay with a JSON API. This repo has working Python examples for DataGuru's eBay scraper APIs: eBay Search and eBay Product Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0013 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## eBay APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [eBay Search](#ebay-search) | Scrape eBay search results including listings, prices, sellers, filters, categories, and pagination. | $0.0013 | [https://dataguru.cc/apis/ebay-search/](https://dataguru.cc/apis/ebay-search/) |
| [eBay Product Details](#ebay-product-details) | Scrape eBay product details, price, condition, seller feedback, specifications, shipping, and return policies. | $0.0013 | [https://dataguru.cc/apis/ebay-product-details/](https://dataguru.cc/apis/ebay-product-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/ebay-scraper-api.git
cd ebay-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py ebay-search
```

## Examples

Every example covers all 2 eBay APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O ebay.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### eBay Search

Scrape eBay search results including listings, prices, sellers, filters, categories, and pagination.

- Endpoint: `POST https://api.dataguru.cc/api/v1/ebay/search`
- Price: $0.0013 per successful request ($1.30 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/ebay-search/
- Documentation: https://dataguru.cc/documentation/ebay-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code to localise results (e.g. US). Default: `US`. |
| `query` | string | yes | Search query or full eBay search URL (e.g. 'macbook pro' or 'https://www.ebay.com/sch/i.html?_nkw=macbook+pro'). |

**Response fields:** `search_metadata`, `search_information`, `search_results`, `popular_filters`, `categories`, `related_searches`, `inline_results`, `pagination`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/ebay/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "macbook pro"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "search_metadata": {
    "status": "Success",
    "ebay_url": "https://example.com/..."
  },
  "search_information": {
    "total_results": 0,
    "total_results_text": "string",
    "query_displayed": "string"
  },
  "search_results": [
    {
      "position": 0,
      "itemId": "1234567890",
      "title": "string",
      "subtitle": "string",
      "is_new_listing": false,
      "seller": {
        "name": "string",
        "feedback": "string",
        "extracted_feedback": 0,
        "positive_feedback_percent": "string"
      },
      "condition": "string",
      "is_sponsored": false,
      "rating": "string",
      "reviews": "string",
      "reviews_link": "https://example.com/...",
      "buying_format": "string",
      "is_best_offer": false,
      "price": "string",
      "extracted_price": 0.0,
      "extracted_price_max": 0.0,
      "original_price": "string",
      "extracted_original_price": 0.0,
      "discount": "string",
      "link": "https://example.com/...",
      "items_sold": "string",
      "extracted_items_sold": 0,
      "watchers": "string",
      "extracted_watchers": 0,
      "bids": {
        "count": 0,
        "time_left": "string"
      },
      "promotion": "string",
      "stock_status": "string",
      "location": "string",
      "epid": "1234567890",
      "extensions": [
        "string"
      ],
      "shipping": "string",
      "extracted_shipping": 0.0,
      "delivery_days": "string",
      "is_free_return": false,
      "sold_date": "2026-01-01T12:00:00Z",
      "thumbnail": "https://example.com/...",
      "shipping_to": "string",
      "product_api_link": "https://example.com/..."
    }
  ],
  "popular_filters": [
    {
      "name": "string",
      "parameter": "string",
      "link": "https://example.com/..."
    }
  ],
  "categories": [
    {
      "name": "string",
      "id": 0,
      "link": "https://example.com/..."
    }
  ],
  "related_searches": [
    {
      "query": "string",
      "link": "https://example.com/..."
    }
  ],
  "inline_results": [
    {
      "title": "string",
      "items": [
        {
          "title": "string",
          "price": "string",
          "extracted_price": 0.0,
          "link": "https://example.com/..."
        }
      ]
    }
  ],
  "pagination": {
    "current": 0,
    "next": "https://example.com/...",
    "other_pages": {}
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "eBay Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### eBay Product Details

Scrape eBay product details, price, condition, seller feedback, specifications, shipping, and return policies.

- Endpoint: `POST https://api.dataguru.cc/api/v1/ebay/products/details`
- Price: $0.0013 per successful request ($1.30 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/ebay-product-details/
- Documentation: https://dataguru.cc/documentation/ebay-product-details/

The examples find the `product_url` with [eBay Search](#ebay-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code to localise results (e.g. US). Default: `US`. |
| `product_url` | string | yes | Full eBay Product URL or Item ID (e.g. 168130314813 or https://www.ebay.com/itm/168130314813). |

**Response fields:** `title`, `itemId`, `product_category`, `seller`, `likes`, `price`, `extracted_price`, `listing_lifecycle`, `condition`, `condition_snippet`, `is_buy_it_now`, `buy_it_now_link`, `availability`, `main_image`, `images`, `shipping_details`, `return_details`, `payment_methods`, `extensions`, `specifications`, `upc`, `item_description_from_seller`, `product`, `about_seller`, `sections`, `sold_out`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/ebay/products/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_url": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "product_results": {
    "title": "string",
    "itemId": "1234567890",
    "product_category": [
      {
        "name": "string",
        "link": "https://example.com/..."
      }
    ],
    "seller": {
      "name": "string",
      "reviews": "string",
      "positive_feedback_percent": "string",
      "thumbnail": "https://example.com/..."
    },
    "likes": 0,
    "price": "string",
    "extracted_price": 0.0,
    "listing_lifecycle": "string",
    "condition": "string",
    "condition_snippet": "string",
    "is_buy_it_now": false,
    "buy_it_now_link": "https://example.com/...",
    "availability": "string",
    "main_image": "https://example.com/...",
    "images": [
      "https://example.com/..."
    ],
    "shipping_details": [
      {
        "shipping_service": "string",
        "shipping_cost": "string",
        "estimated_delivery": "string"
      }
    ],
    "return_details": {
      "returns_accepted": false,
      "return_period": "string",
      "return_shipping_paid_by": "string"
    },
    "payment_methods": [
      "string"
    ],
    "extensions": [
      "string"
    ],
    "specifications": [
      {
        "name": "string",
        "value": "string"
      }
    ],
    "upc": "string",
    "item_description_from_seller": "string",
    "product": {
      "product_id": "1234567890",
      "rating": 0.0,
      "feature_rating": {},
      "reviews": 0,
      "reviews_histogram": {}
    },
    "about_seller": {
      "name": "string",
      "bio": "string",
      "positive_feedback_percent": 0.0,
      "items_sold": 0,
      "joined": "string",
      "link": "https://example.com/...",
      "contact": "string",
      "feature_rating": {},
      "popular_categories": [
        {
          "name": "string",
          "link": "https://example.com/..."
        }
      ],
      "reviews": {
        "all_products": {
          "total": 0,
          "reviews": [
            "string"
          ]
        }
      }
    },
    "sections": [
      "string"
    ],
    "sold_out": false
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "eBay Product Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
