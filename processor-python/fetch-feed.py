import requests
import json
import os

def fetch_and_filter_feed():
    # Searching for KitKat specifically to match your query
    url = "https://world.openfoodfacts.org/cgi/search.pl?search_terms=kitkat&json=1"
    
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    print("Fetching real-time product feed...")
    response = requests.get(url)
    data = response.json()

    data_dir = os.path.join(base_dir, 'data')
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)

    data_json_path = os.path.join(data_dir, 'raw_data.json')
    with open(data_json_path, 'w') as f:
        json.dump(data, f, indent=4)


    bespoke_feed = [
        product for product in data.get('products', [])
        if product.get('product_name') and product.get('image_url')
    ]

    cleaned_path = os.path.join(data_dir, 'cleaned_feed.json')
    with open(cleaned_path, 'w') as f:
        json.dump(bespoke_feed, f, indent=4)

    print(f"Success! {len(bespoke_feed)} products processed and saved to {cleaned_path}")

if __name__ == "__main__":
    fetch_and_filter_feed()