import subprocess
import json

# The specific Page ID you provided
PAGE_ID = "103950529246908"

# This tells the collector tool to find all active ads for that page
command = f'python -m meta_ads_collector --page-ids {PAGE_ID} --country US --status active --max-results 100000 -o ads.json'
subprocess.run(command, shell=True, check=True)

# This reads the list of ads the tool found
with open("ads.json", "r") as f:
    ads = json.load(f)

# This writes just the final count to a simple file for Carrd to read later
with open("count.json", "w") as f:
    json.dump({"count": len(ads)}, f)

print(f"Found {len(ads)} active ads for Page ID {PAGE_ID}.")
