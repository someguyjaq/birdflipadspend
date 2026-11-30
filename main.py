import json
import os
from meta_ads_collector import MetaAdsCollector

PAGE_ID = "103950529246908"
PROXY_URL = os.environ.get("RESIDENTIAL_PROXY_URL") # Reads the secret

def main():
    # Pass the proxy directly to the collector
    with MetaAdsCollector(proxy=PROXY_URL) as collector:
        ads = list(collector.search(
            query="",
            country="US",
            page_ids=[PAGE_ID],
            max_results=100000
        ))
        
        with open("count.json", "w") as f:
            json.dump({"count": len(ads)}, f)
        print(f"Success! Found {len(ads)} ads for Page {PAGE_ID}.")

if __name__ == "__main__":
    main()
