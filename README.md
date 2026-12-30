# eBay Scraper API

Scrape eBay with a JSON API. This repo has working Python examples for DataGuru's eBay scraper APIs: eBay Search and eBay Product Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## eBay APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [eBay Search](#ebay-search) | Scrape eBay search results including listings, prices, conditions, filters, categories, related searches, and pagination. Accepts a keyword or an eBay search or category browse URL. | $0.0026 | [https://dataguru.cc/apis/ebay-search/](https://dataguru.cc/apis/ebay-search/) |
| [eBay Product Details](#ebay-product-details) | Scrape eBay product details, price, condition, seller feedback, specifications, shipping, and return policies. | $0.0012 | [https://dataguru.cc/apis/ebay-product-details/](https://dataguru.cc/apis/ebay-product-details/) |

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

Scrape eBay search results including listings, prices, conditions, filters, categories, related searches, and pagination. Accepts a keyword or an eBay search or category browse URL.

- Endpoint: `POST https://api.dataguru.cc/api/v1/ebay/search`
- Price: $0.0026 per successful request ($2.60 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/ebay-search/
- Documentation: https://dataguru.cc/documentation/ebay-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of listings to return (1-60). One eBay results page holds up to 60. Default: `60`. |
| `location` | string | no | Two-letter country code to localise results (e.g. US, SG). UK is accepted and mapped to GB. Default: `US`. |
| `query` | string | yes | Search query or full eBay search/browse URL (e.g. 'macbook pro' or 'https://www.ebay.com/b/...'). |

**Response fields:** `error`, `search_metadata`, `search_information`, `search_results`, `popular_filters`, `categories`, `related_searches`, `inline_results`, `pagination`, plus `_metadata`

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
    "ebay_url": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro"
  },
  "search_information": {
    "total_results": 36000,
    "total_results_text": "36,000+ results for macbook pro",
    "query_displayed": null
  },
  "search_results": [
    {
      "position": 23,
      "itemId": "307325343147",
      "title": "Apple MacBook Pro 15\" i7-7920HQ 16GB 512GB SSD Space Gray MPTR2LL/A 84% Health",
      "subtitle": "2017 · 15.4 in",
      "is_new_listing": false,
      "seller": {
        "name": "preownedtech",
        "feedback": "119.4K",
        "extracted_feedback": 119400,
        "positive_feedback_percent": "99.6"
      },
      "condition": "Pre-Owned",
      "is_sponsored": true,
      "rating": "",
      "reviews": "",
      "reviews_link": "",
      "buying_format": "auction",
      "is_best_offer": false,
      "price": "$111.50",
      "extracted_price": 111.5,
      "extracted_price_max": null,
      "original_price": "",
      "extracted_original_price": null,
      "discount": "",
      "link": "https://www.ebay.com/itm/307325343147?_skw=macbook+pro&itmmeta=01M9WWXZQ4129TBNHQK8VV9TM3&hash=item478e0495ab:g:q1AAAeSwdy9rGJML&itmprp=enc%3AAQALAAAA8CHNgUiiE%2FjQhlDTaMiAde%2BJ1JT1%2BP3Yn9o2GU8Onpi4keDipoJ78ibSWsZ747qjCOOx4Nua2TVgkS%2FxeWtrPTOsQmy5lW4cAonuKrc9WK%2B1%2B2yfOvK7wkojVA%2FjMt%2B2Ukm0zeYh4BJsdEjvb9kvtv36ekudsAXGLcJ5cPqRPWkYS2lrTxFOmXp8KRR8ohg14vdhjiTN2I68hRBWOn0qIPtXr2IG0xbS8vCcHhNxGjsyfueUW2D2leDPs9traaWRb6ctSVTSSMMe5ne4bSoiye68zry3qF%2BRiq4RWQjg45eLis4sQNEvV8cVnLuHOq2sPg%3D%3D%7Ctkp%3ABk9SR-r795zPaA",
      "items_sold": "",
      "extracted_items_sold": null,
      "watchers": "",
      "extracted_watchers": null,
      "bids": {
        "count": 51,
        "time_left": "14m left (Today 04:20 PM)"
      },
      "promotion": "",
      "stock_status": "",
      "location": "Located in United States",
      "epid": null,
      "extensions": [
        "preownedtech 99.6% positive (119.4K)"
      ],
      "shipping": "Free delivery",
      "extracted_shipping": 0,
      "delivery_days": "",
      "is_free_return": true,
      "sold_date": null,
      "thumbnail": "https://i.ebayimg.com/images/g/q1AAAeSwdy9rGJML/s-l500.webp",
      "shipping_to": "",
      "product_api_link": "https://api.dataguru.com/ebay/product?api_key=&product_id=307325343147"
    },
    {
      "position": 29,
      "itemId": "336941445350",
      "title": "Apple Macbook Pro 13\" - i5 A1708 8GB 16GB + 256GB 512GB SSD - Ventura - Silver",
      "subtitle": "2017 · 13 in",
      "is_new_listing": false,
      "seller": {
        "name": "meepo-tek",
        "feedback": "14.3K",
        "extracted_feedback": 14300,
        "positive_feedback_percent": "99.7"
      },
      "condition": "Pre-Owned",
      "is_sponsored": true,
      "rating": "",
      "reviews": "",
      "reviews_link": "",
      "buying_format": "Buy It Now",
      "is_best_offer": false,
      "price": "$219.00 to $279.00",
      "extracted_price": 219,
      "extracted_price_max": 279,
      "original_price": "",
      "extracted_original_price": null,
      "discount": "",
      "link": "https://www.ebay.com/itm/336941445350?_skw=macbook+pro&itmmeta=01M9WWXZQ558DNBKZNQ67N7NRE&hash=item4e734670e6:g:0kgAAeSwSwhqaoR8&itmprp=enc%3AAQALAAAAwCHNgUiiE%2FjQhlDTaMiAde%2Bu0UiWOqsTfbqSJmgdSXe6dDQaKkS2ESFFOwG%2FskE06SvZo5oTRKl%2B%2FcWXQ4lT0mtlP3Dl1a9oartS0jZrCFEmwSutcAa440TgwmBzNuNZlAVqUvd%2B%2F1QaWukCS959ilH3XNlLAiVRBnzqpA3e2cYTHK8EPuiTmZe%2BMqOuiKT9NMfm11mu2PXRSLciW3aFbr50xf2QgDjBTGqJuHqePPSAvlgFI59L1HdkhUUU5ZSlow%3D%3D%7Ctkp%3ABlBMUOz795zPaA",
      "items_sold": "",
      "extracted_items_sold": null,
      "watchers": "1+ watchers",
      "extracted_watchers": 1,
      "bids": null,
      "promotion": "Save up to 5% when you buy more",
      "stock_status": "",
      "location": "Located in United States",
      "epid": null,
      "extensions": [
        "meepo-tek 99.7% positive (14.3K)"
      ],
      "shipping": "Free delivery",
      "extracted_shipping": 0,
      "delivery_days": "",
      "is_free_return": true,
      "sold_date": null,
      "thumbnail": "https://i.ebayimg.com/images/g/0kgAAeSwSwhqaoR8/s-l500.webp",
      "shipping_to": "",
      "product_api_link": "https://api.dataguru.com/ebay/product?api_key=&product_id=336941445350"
    },
    {
      "position": 46,
      "itemId": "376410092100",
      "title": "2021 Apple M1 Pro MacBook Pro 14\" 16GB/512GB SSD - (Space Gray) A2442 w/Warranty",
      "subtitle": "2021 · 14.2 in",
      "is_new_listing": false,
      "seller": {
        "name": "tekdeals",
        "feedback": "92.7K",
        "extracted_feedback": 92700,
        "positive_feedback_percent": "99.9"
      },
      "condition": "Good - Refurbished",
      "is_sponsored": true,
      "rating": "4.5",
      "reviews": "",
      "reviews_link": "",
      "buying_format": "Buy It Now",
      "is_best_offer": false,
      "price": "$699.00",
      "extracted_price": 699,
      "extracted_price_max": null,
      "original_price": "$1,999.00",
      "extracted_original_price": 1999,
      "discount": "",
      "link": "https://www.ebay.com/itm/376410092100?_skw=macbook+pro&epid=6062543822&itmmeta=01M9WWXZQ7NA7RHRJDSD0RRYC6&hash=item57a3ca3244:g:Dn4AAeSw0lVo6XHF&itmprp=enc%3AAQALAAAA0CHNgUiiE%2FjQhlDTaMiAde8D89IvG4pfbw%2BuBCtJt7%2Fs%2FNZ7BmIbfzoV%2F%2B2GZ8EIRuK94vsnz9oBF3RKTky3BusQVwYEQgo2KmGqXWXjJ7kCLMf4OKjDj3SWlrbGgWzn5wfMh9Zjf9XI3gNXopIzUV5A%2BcHYv8BHAOEAz6RJsb3ev84RymxacFT1M6uKx5fLWbN7VC2oueeL4wReFd%2Fr1hAzcBoDu%2BCgqTfQJeI--GdTPbUzg51CsuegkQNrk0cdX7umj2sWSe7WHJTY279424M%3D%7Ctkp%3ABk9SR-7795zPaA",
      "items_sold": "735 sold",
      "extracted_items_sold": 735,
      "watchers": "",
      "extracted_watchers": null,
      "bids": null,
      "promotion": "",
      "stock_status": "Almost gone",
      "location": "Located in United States",
      "epid": "6062543822",
      "extensions": [
        "tekdeals 99.9% positive (92.7K)",
        "eBay Refurbished"
      ],
      "shipping": "Free delivery in 2-3 days",
      "extracted_shipping": 0,
      "delivery_days": "2-3",
      "is_free_return": true,
      "sold_date": null,
      "thumbnail": "https://i.ebayimg.com/images/g/Dn4AAeSw0lVo6XHF/s-l500.webp",
      "shipping_to": "",
      "product_api_link": "https://api.dataguru.com/ebay/product?api_key=&product_id=376410092100"
    }
  ],
  "popular_filters": [
    {
      "name": "32 GB",
      "parameter": "RAM%20Size=32%20GB",
      "link": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&RAM%2520Size=32%2520GB"
    },
    {
      "name": "16 GB",
      "parameter": "RAM%20Size=16%20GB",
      "link": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&RAM%2520Size=16%2520GB"
    },
    {
      "name": "64 GB",
      "parameter": "RAM%20Size=64%20GB",
      "link": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&RAM%2520Size=64%2520GB"
    }
  ],
  "categories": [
    {
      "name": "Computers/Tablets & Networking",
      "id": 58058,
      "link": "https://www.ebay.com/sch/58058/i.html?_nkw=macbook+pro"
    },
    {
      "name": "Laptops & Netbooks",
      "id": 175672,
      "link": "https://www.ebay.com/sch/175672/i.html?_nkw=macbook+pro"
    },
    {
      "name": "PC Laptops & Netbooks",
      "id": 177,
      "link": "https://www.ebay.com/sch/177/i.html?_nkw=macbook+pro"
    }
  ],
  "related_searches": [
    {
      "query": "macbook air",
      "link": "https://www.ebay.com/sch/i.html?_nkw=macbook+air&_sop=12"
    },
    {
      "query": "macbook pro m1",
      "link": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro+m1&_sop=12"
    },
    {
      "query": "macbook pro m3",
      "link": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro+m3&_sop=12"
    }
  ],
  "inline_results": [
    {
      "title": "Trending auctions",
      "items": [
        {
          "title": "Apple MacBook Pro 15\" i7-7920HQ 16GB 512GB SSD Space Gray MPTR2LL/A 84% HealthOpens in a new window or tab",
          "price": "$111.50",
          "extracted_price": 111.5,
          "link": "https://www.ebay.com/itm/307325343147?_skw=macbook+pro&itmmeta=01M9WWXZT1VD4KMHR72Y086P0P&hash=item478e0495ab:g:q1AAAeSwdy9rGJML"
        },
        {
          "title": "Apple MacBook Pro 13in A2338 M1 8GB RAM 256GB SSD Silver (2020)Opens in a new window or tab",
          "price": "$350.00",
          "extracted_price": 350,
          "link": "https://www.ebay.com/itm/900155456511?_skw=macbook+pro&itmmeta=01M9WWXZT1T7KN7YJPHY968GHK&hash=itemd195723bff:g:KRcAAeSwleRrDcax"
        }
      ]
    },
    {
      "title": "Quality pre-owned picks",
      "items": [
        {
          "title": "Apple MacBook Pro 15\" 16GB 3.4Ghz i7 Retina 256GB SSD Monterey - 3 Year WarrantyOpens in a new window or tab",
          "price": "$439.00",
          "extracted_price": 439,
          "link": "https://www.ebay.com/itm/234367865493?_skw=macbook+pro&itmmeta=01M9WWXZT1ZM0NQQ7CN7SSA8Y4&hash=item369169d295:g:sYAAAOSwGcBjhTyv&itmprp=enc%3AAQALAAAA0CHNgUiiE%2FjQhlDTaMiAde%2Bllp2bVkBBwRZERQPdVEXATNi8gqiwTodWtOO%2BdaKfj%2Brw6%2BlYtSvTn%2FcwhpqBA3%2BIBeJt779qL6CLPD0JKRpxyaXNnmEmtz1xr%2BXRB5k3SP%2Bxz5qe8L40vfLFqdBdhVuMOIgqYee4hOrDXjsvZ8cXVFeXqxD%2BQvl%2Ba8baGStu8ayZ3NwrURAUE1y8gUPIXkjxM3Zb0TYr9FKPtKO%2F0tw4SI2Nk5yrjfhwmoge3gcKZGkmDbQHj6lse9bGT21lVtA%3D%7Ctkp%3ABlBMUKj995zPaA"
        },
        {
          "title": "Apple MacBook Pro 16\" 512GB SSD 16GB A2141 4.5Ghz i7 OS Tahoe - 1 Year WarrantyOpens in a new window or tab",
          "price": "$539.00",
          "extracted_price": 539,
          "link": "https://www.ebay.com/itm/236495878573?_skw=macbook+pro&itmmeta=01M9WWXZT1Z595H3968FCA39C5&hash=item371040b9ad:g:kpgAAeSwrxBqzVGI&itmprp=enc%3AAQALAAAA0CHNgUiiE%2FjQhlDTaMiAde%2FrAWj72Er5OgfXppNXBmnj9Fy0b%2BKObiZKbiscGj%2FmuNtu3CqRM9n3To092fS7jIykQeb3wweO0twoDXvgM2b1HSbnUkHOAn%2FkPY5npOe0UbQgMQTyQtYv9bk7XEdZfQeCHfc%2BOV7EfmfM80FPA52VKSg9Wsi5GZ8WZy2QvjfncxhcStSvbjz9H0WgPOGhRxgnSp2%2BhPqKRic9SpGTpUIaeaBItqmdD6AOPkmimV8MaGaWvGiRZSTqmoaG%2BLXiyp4%3D%7Ctkp%3ABlBMUKr995zPaA"
        }
      ]
    },
    {
      "title": "Other Popular Brands",
      "items": [
        {
          "title": "Dell Latitude 5430 10-Core i7-1255U 4.70GHz 512GB SSD 16GB RAM Win 11 Pro - READOpens in a new window or tab",
          "price": "$260.00",
          "extracted_price": 260,
          "link": "https://www.ebay.com/itm/407424609168?_skw=macbook+pro&itmmeta=01M9WWXZT1HFV6HGZ4XE4SJNRE&hash=item5edc662b90:g:qPcAAeSwX81rGrrb&itmprp=enc%3AAQALAAAA8CHNgUiiE%2FjQhlDTaMiAde8BZ8UCBtgIwwAl9nrsJtXDo8bkq9PSqfECvhnpNjEmrAMS9T7DQ5dVNJU6He2HF%2F1b6JfOjmlE4sm0D8%2BXRXXEigr%2F4p3G8uFWgaYHlAq4JnM6Oxq6uHVS%2FLYhvvArnBrSNhIHQET%2B0HWjegjv4I80FgN2IIqQqiT4juyKpBqPFx%2FzXVoHYxuXbWhKswNqo3jGVRakfGY6xYQGN%2FKdr6YI2inrZpRzoFoJm%2B4o8ZFMiwl%2Fwo8uEcgWcbBwECvh6lbxPAFc8eW6kPxcMIfh0UBumac8vHf5BQeS1fh12ZstFw%3D%3D%7Ctkp%3ABFBMqv33nM9o"
        },
        {
          "title": "HP EliteBook 840 G11 Core Ultra 5 125U 16GB RAM 512GB SSD 14\" Win 11 Pro TestedOpens in a new window or tab",
          "price": "$493.99",
          "extracted_price": 493.99,
          "link": "https://www.ebay.com/itm/227632015163?_skw=macbook+pro&itmmeta=01M9WWXZT19JT1M2PXCZY37JR2&hash=item34ffece73b:g:CVwAAeSwLSdrCYHc&itmprp=enc%3AAQALAAAA8CHNgUiiE%2FjQhlDTaMiAde%2FA1ujKLpx2cWl0dOBhbairXNp9z9JhgPS0%2F5v3aKAnjWCAs5OCXBbVZfLRkzo8USmIIV6QwEGB%2FwHUhtFYI5qCuV5EbDP%2BNxByLPpuxy4rSSHWKorToFtLKipIxr0Arj8gMHUiCi2Yom9OknGx9D26Xh1r3z%2Fp%2BuR3uJxQdMQKd6cHFDauXkJlH437J6xpxijpgFlafeNlFQWuBm1lXIuFyKPYW4P9aEoDriN7qJTmpR%2B5szueXZeg7KWhvI23WaXzSNCPszOU9fkQ%2B3tUt7aTRnDv1lWIpCdPXk19lcUxwQ%3D%3D%7Ctkp%3ABFBMqv33nM9o"
        }
      ]
    }
  ],
  "pagination": {
    "current": 1,
    "next": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=2",
    "other_pages": {
      "1": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=1",
      "2": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=2",
      "3": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=3",
      "4": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=4",
      "5": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=5&rt=nc",
      "6": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=6&rt=nc",
      "7": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=7&rt=nc",
      "8": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=8&rt=nc",
      "9": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=9&rt=nc",
      "10": "https://www.ebay.com/sch/i.html?_nkw=macbook+pro&_pgn=10&rt=nc"
    }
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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/ebay-product-details/
- Documentation: https://dataguru.cc/documentation/ebay-product-details/

The examples find the `product_url` with [eBay Search](#ebay-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | no | Two-letter country code to localise results (e.g. US, SG). UK is accepted and mapped to GB. Default: `US`. |
| `product_url` | string | yes | Full eBay Product URL or Item ID (e.g. 168130314813 or https://www.ebay.com/itm/168130314813). |

**Response fields:** `error`, `itemId`, `product_url`, `product_results`, plus `_metadata`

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
    "title": "2020 Apple MacBook Pro 13&#034; i7 2.3GHz/16GB/51<wbr/>2GB - (Space Gray) A2251 w/Warranty",
    "itemId": "374922753524",
    "product_category": [],
    "seller": {
      "name": "Tek Deals Store",
      "reviews": "93705",
      "positive_feedback_percent": "99.9%",
      "thumbnail": "https://i.ebayimg.com/images/g/3nkAAeSwrYtqtWz4/s-l64.jpg"
    },
    "likes": 1,
    "price": "US 401.00",
    "extracted_price": 401.0,
    "listing_lifecycle": "2027-01-08T18:25:43.000Z",
    "condition": "",
    "condition_snippet": "",
    "is_buy_it_now": true,
    "buy_it_now_link": "https://www.ebay.com/atc/binctr?item=374922753524&quantity=1&fromPage=4429486&rev=95&fb=1&gch=1",
    "availability": "350 sold",
    "main_image": "https://i.ebayimg.com/thumbs/images/g/6ogAAOSwwy9k-1kS/s-l300.webp",
    "images": [
      {
        "link": "https://i.ebayimg.com/thumbs/images/g/6ogAAOSwwy9k-1kS/s-l300.webp",
        "variant": "2020 MacBook Pro 13″ in space gray with black trim, displaying home screen apps and weather."
      },
      {
        "link": "data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7",
        "variant": "2020 Apple MacBook Pro 13\" i7 2.3GHz/16GB/512GB in space gray with 1-year warranty, battery life, and “What’s In The Box” text."
      }
    ],
    "shipping_details": {
      "shipping_cost": "Free",
      "delivery_estimate": "",
      "zip_code": "",
      "full_delivery_text": "Located in: San Marcos, California, United States",
      "seller_location": "Located in: San Marcos, California, United States"
    },
    "return_details": {
      "full_return_text": "30 days returns . Seller pays for return shipping .",
      "return_period": "30 days returns",
      "return_shipping_paid_by": "Seller",
      "accepts_returns": true
    },
    "payment_methods": [
      "Klarna Installment",
      "PayPal",
      "Venmo",
      "Google Pay",
      "Visa"
    ],
    "extensions": [
      "Add to watchlist - 1.6K watchers"
    ],
    "specifications": [
      {
        "name": "Condition",
        "value": "Good - RefurbishedThe item shows moderate wear and is backed by a one year warranty. It is fully functional and has been professionally refurbished, inspected and cleaned to good condition by qualified sellers. The item includes original or new accessories and will come in a new generic packaging. See the seller's listing for full details.See all condition definitionsopens in a new window or tab"
      },
      {
        "name": "Seller Notes",
        "value": "“Signs of wear do not affect the normal use/functions of the item. Does not come in its original ...Read moreabout the seller notes“Signs of wear do not affect the normal use/functions of the item. Does not come in its original packaging.”Read Lessabout the seller notes"
      }
    ],
    "upc": "",
    "item_description_from_seller": "https://itm.ebaydesc.com/itmdesc/374922753524?t=1793839226000&category=111422&seller=tekdeals&excSoj=1&ver=909319351&excTrk=1&lsite=0&ittenable=true&domain=ebay.com&descgauge=1&cspheader=1&oneClk=2&secureDesc=1&epbedesc=1&lang=en",
    "product": {
      "product_id": "374922753524",
      "rating": 5,
      "feature_rating": [
        {
          "text": "Accurate description",
          "percentage": 97
        },
        {
          "text": "Reasonable shipping cost",
          "percentage": 101
        }
      ],
      "reviews": 93705,
      "reviews_histogram": {
        "1": 7,
        "2": 20,
        "3": 66,
        "4": 14042,
        "5": 79570
      }
    },
    "about_seller": {
      "name": "Tek Deals Store",
      "bio": "",
      "positive_feedback_percent": 99.9,
      "items_sold": 350,
      "joined": "",
      "link": "https://www.ebay.com/str/tekdealsstore?_trksid=p4429486.m3561.l161210",
      "contact": "",
      "feature_rating": [
        {
          "text": "Accurate description",
          "rating": 4.84
        },
        {
          "text": "Reasonable shipping cost",
          "rating": 5.05
        }
      ],
      "popular_categories": [],
      "reviews": {
        "all_products": {
          "total": 93705,
          "reviews": []
        }
      }
    },
    "sections": [],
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
