import json
import datetime
from meta_ads_collector import MetaAdsCollector

PAGE_ID = "103950529246908"

def main():
    try:
        with MetaAdsCollector() as collector:
            ads = list(collector.search(
                query="",
                country="AU",
                page_ids=[PAGE_ID],
                max_results=5  # only need one for page-level data
            ))
            if not ads:
                print("No ads found—cannot retrieve page spend.")
                return
            
            # Enrich the first ad to attach page-level data
            ad = ads[0]
            collector.enrich_ad(ad)
            
            # Try the page_spend field (may be a dict or object)
            page_spend = getattr(ad, 'page_spend', None)
            print(f"Raw page_spend: {page_spend}")
            
            # Extract the lifetime lower bound if present
            if page_spend and isinstance(page_spend, dict):
                lifetime = page_spend.get('lifetime_by_disclaimer', [])
                if lifetime:
                    total = sum(item.get('spend', 0) for item in lifetime)
                    print(f"Lifetime spend: {total}")
                    page_spend_value = total
                else:
                    page_spend_value = 0
            else:
                page_spend_value = 0
        
    except Exception as e:
        print(f"Scrape failed: {e}")
        return

    data = {
        "count": page_spend_value,
        "last_updated": datetime.datetime.now(datetime.timezone.utc).isoformat()
    }
    with open("count.json", "w") as f:
        json.dump(data, f)
    print(f"Wrote count.json with lifetime_spend={page_spend_value}")

if __name__ == "__main__":
    main()
