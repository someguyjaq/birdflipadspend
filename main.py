import json
import datetime
from meta_ads_collector import MetaAdsCollector

PAGE_ID = "103950529246908"

def main():
    try:
        with MetaAdsCollector() as collector:
            ads = list(collector.search(
                query="",
                country="US",
                page_ids=[PAGE_ID],
                max_results=100000
            ))
        count = len(ads)
        print(f"Success! Found {count} active ads.")
    except Exception as e:
        print(f"Scrape failed: {e}")
        print("Keeping the previous count unchanged.")
        return  # Exit without overwriting count.json

    data = {
        "count": count,
        "last_updated": datetime.datetime.now(datetime.timezone.utc).isoformat()
    }
    with open("count.json", "w") as f:
        json.dump(data, f)
    print(f"Wrote count.json with count={count}")

if __name__ == "__main__":
    main()
