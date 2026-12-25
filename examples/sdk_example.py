"""eBay scraper API: DataGuru Python SDK example.

Runs DataGuru's eBay APIs and prints the JSON they return:
  - eBay Search: $0.027 per successful request ($27.00 per 1,000)
  - eBay Product Details: $0.0036 per successful request ($3.60 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py ebay-search
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def ebay_search(dg):
    """eBay Search: Scrape eBay search results including listings, prices, conditions, filters, categories, related searches, and pagination. Accepts a keyword or an eBay search or category browse URL."""
    return dg.call(
        "ebay-search",
        query="macbook pro",
    )


def ebay_product_details(dg):
    """eBay Product Details. Finds a URL with eBay Search first (both calls are billed)."""
    results = ebay_search(dg)
    url = first_url(results, r"https://www\.ebay\.com/itm/\d+")
    return dg.call("ebay-product-details", product_url=url)


EXAMPLES = {
    "ebay-search": ebay_search,
    "ebay-product-details": ebay_product_details,
}
DEFAULT = ['ebay-search', 'ebay-product-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
