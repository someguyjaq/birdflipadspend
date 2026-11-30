import json
from meta_ads_collector import MetaAdsCollector

# The specific Page ID you provided
PAGE_ID = "103950529246908"

def main():
    # Initialize the collector
    with MetaAdsCollector() as collector:
        # Use the Python API directly, which supports the page_ids filter
        ads = list(collector.search(
            query="",              # Query can be empty when using page_ids
            country="US",
            page_ids=[PAGE_ID],    # This is the correct parameter for the Python API
            max_results=100000
        ))
        
        # Write the simple count to the file Carrd will read
        with open("count.json", "w") as f:
            json.dump({"count": len(ads)}, f)
        
        print(f"Found {len(ads)} active ads for Page ID {PAGE_ID}.")

if __name__ == "__main__":
    main()
