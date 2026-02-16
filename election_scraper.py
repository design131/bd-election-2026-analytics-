import requests
from bs4 import BeautifulSoup
import json
import csv

URL = "https://www.thedailystar.net/news/national-election-2026"

print("Downloading election page...")
headers = {"User-Agent": "Mozilla/5.0"}
html = requests.get(URL, headers=headers).text

print("Extracting Drupal settings JSON...")
soup = BeautifulSoup(html, "html.parser")
script = soup.find("script", {"data-drupal-selector": "drupal-settings-json"})
if not script:
    raise Exception("Drupal JSON not found!")
data = json.loads(script.string)

print("Extracting constituency data...")
election_data = data.get("electionMapBlock", {})
seats_data = election_data.get("constituencyData", {})
print(f"Constituencies found: {len(seats_data)}")

print("Processing results...")
rows = []

for seat_key, seat_info in seats_data.items():
    seat_name = seat_info.get("seat_name", seat_key)
    district = seat_info.get("district", "")
    division = seat_info.get("division", "")
    candidates = seat_info.get("candidates", [])
    
    if not candidates:
        continue
    
    sorted_candidates = sorted(candidates, key=lambda x: int(x.get("votes", 0)), reverse=True)
    valid_candidates = [c for c in sorted_candidates if int(c.get("votes", 0)) > 0]
    
    if len(valid_candidates) >= 2:
        winner = valid_candidates[0]
        runner_up = valid_candidates[1]
        winner_votes = int(winner.get("votes", 0))
        runner_votes = int(runner_up.get("votes", 0))
        
        rows.append({
            "Constituency": seat_name.replace("_", " ").title(),
            "District": district,
            "Division": division,
            "Winner": winner.get("title", "Unknown"),
            "Winning Party": winner.get("party_name", "Unknown"),
            "Winner Votes": winner_votes,
            "Runner-up": runner_up.get("title", "Unknown"),
            "Runner-up Party": runner_up.get("party_name", "Unknown"),
            "Runner-up Votes": runner_votes,
            "Vote Difference": winner_votes - runner_votes,
            "Total Candidates": len(candidates)
        })
    elif len(valid_candidates) == 1:
        winner = valid_candidates[0]
        winner_votes = int(winner.get("votes", 0))
        
        rows.append({
            "Constituency": seat_name.replace("_", " ").title(),
            "District": district,
            "Division": division,
            "Winner": winner.get("title", "Unknown"),
            "Winning Party": winner.get("party_name", "Unknown"),
            "Winner Votes": winner_votes,
            "Runner-up": "No runner-up",
            "Runner-up Party": "N/A",
            "Runner-up Votes": 0,
            "Vote Difference": winner_votes,
            "Total Candidates": len(candidates)
        })

print(f"Rows extracted: {len(rows)}")

output_file = "bd_election_2026_results.csv"
if len(rows) == 0:
    print("\n⚠️  WARNING: No data extracted!")
else:
    rows.sort(key=lambda x: x["Constituency"])
    
    print(f"\nWriting CSV → {output_file}")
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "Constituency", "District", "Division", "Winner", "Winning Party",
            "Winner Votes", "Runner-up", "Runner-up Party", "Runner-up Votes",
            "Vote Difference", "Total Candidates"
        ])
        writer.writeheader()
        writer.writerows(rows)
    
    print("✅ Done!")
    print(f"Total constituencies exported: {len(rows)}")
