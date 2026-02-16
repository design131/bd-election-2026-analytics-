import csv
from collections import defaultdict

constituencies = []
with open('bd_election_2026_results.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    constituencies = list(reader)

close_races = [r for r in constituencies if int(r['Vote Difference']) < 10000 and int(r['Vote Difference']) > 0]

races_by_party = defaultdict(list)
for race in close_races:
    races_by_party[race['Winning Party']].append(race)

print("="*90)
print("CLOSE RACES (Vote Difference < 10,000) - SORTED BY WINNING PARTY")
print("="*90)

for party in sorted(races_by_party.keys()):
    races = races_by_party[party]
    print(f"\n{'='*90}")
    print(f"🏆 {party.upper()}: {len(races)} close victories")
    print(f"{'='*90}")
    
    for race in sorted(races, key=lambda x: int(x['Vote Difference'])):
        print(f"   {race['Constituency']:20} beat {race['Runner-up Party']:40} by {int(race['Vote Difference']):>5,} votes")

print("\n" + "="*90)
print("SUMMARY BY PARTY")
print("="*90)
print(f"{'Party':<50} {'Close Wins':<15} {'Avg Margin':<15}")
print("-"*90)

for party in sorted(races_by_party.keys()):
    races = races_by_party[party]
    avg_margin = sum(int(r['Vote Difference']) for r in races) / len(races)
    print(f"{party:<50} {len(races):<15} {avg_margin:>14,.0f}")

print("-"*90)
print(f"{'TOTAL':<50} {len(close_races):<15}")
print("="*90)
