import os

from crawlora_cotopaxi import CotopaxiClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CotopaxiClient(api_key=api_key) as client:
    products = client.products(limit=2)
    print('products', products)
    product = client.product(handle='rayu-rain-parka-womens')
    print('product', product)
