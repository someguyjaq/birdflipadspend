import json
import datetime
from meta_ads_collector import MetaAdsCollector

PAGE_ID = "103950529246908"

def main():
    with MetaAdsCollector() as collector:
        ads = list(collector.search(
            query="",
            country="AU",
            page_ids=[PAGE_ID],
            max_results=5
        ))
        if not ads:
            print("No ads found")
            return

        page_spend = None
        for ad in ads:
            collector.enrich_ad(ad)
            if ad.page_spend:
                page_spend = ad.page_spend
                break

        print("page_spend:", page_spend)

        if page_spend and isinstance(page_spend, dict):
            lifetime = page_spend.get("lifetime_by_disclaimer", [])
            total = sum(item.get("spend", 0) for item in lifetime)
            print("lifetime_total:", total)
        else:
            total = 0

    data = {
        "count": total,
        "last_updated": datetime.datetime.now(datetime.timezone.utc).isoformat()
    }
    with open("count.json", "w") as f:
        json.dump(data, f)
    print("Wrote count.json with count =", total)

if __name__ == "__main__":
    main()
