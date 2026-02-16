import csv
from collections import defaultdict

constituencies = []
with open('bd_election_2026_results.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    constituencies = list(reader)

print("="*70)
print("BANGLADESH ELECTION 2026 - ANALYSIS")
print("="*70)

print(f"\n📊 OVERALL STATISTICS")
print(f"   Total Constituencies: {len(constituencies)}")

party_wins = defaultdict(int)
party_runner_up = defaultdict(int)

for row in constituencies:
    party_wins[row['Winning Party']] += 1
    if row['Runner-up Party'] != 'N/A':
        party_runner_up[row['Runner-up Party']] += 1

print(f"\n🏆 SEATS WON BY PARTY")
for party, count in sorted(party_wins.items(), key=lambda x: x[1], reverse=True):
    percentage = (count / len(constituencies)) * 100
    print(f"   {party}: {count} seats ({percentage:.1f}%)")

print(f"\n🥈 RUNNER-UP POSITIONS")
for party, count in sorted(party_runner_up.items(), key=lambda x: x[1], reverse=True)[:5]:
    print(f"   {party}: {count} times")

division_winners = defaultdict(lambda: defaultdict(int))
for row in constituencies:
    division_winners[row['Division']][row['Winning Party']] += 1

print(f"\n🗺️  PERFORMANCE BY DIVISION")
for division in sorted(division_winners.keys()):
    print(f"\n   {division}:")
    for party, count in sorted(division_winners[division].items(), key=lambda x: x[1], reverse=True):
        print(f"      {party}: {count}")

close_races = [r for r in constituencies if int(r['Vote Difference']) < 10000 and int(r['Vote Difference']) > 0]
print(f"\n🔥 CLOSEST RACES (vote difference < 10,000)")
print(f"   Total close races: {len(close_races)}")
print(f"\n   All close races:")
for race in sorted(close_races, key=lambda x: int(x['Vote Difference'])):
    print(f"      {race['Constituency']}: {race['Winning Party']} beat {race['Runner-up Party']} by {race['Vote Difference']} votes")

landslides = [r for r in constituencies if int(r['Vote Difference']) > 100000]
print(f"\n💥 LANDSLIDE VICTORIES (vote difference > 100,000)")
print(f"   Total landslides: {len(landslides)}")
print(f"\n   Top 5 biggest margins:")
for race in sorted(landslides, key=lambda x: int(x['Vote Difference']), reverse=True)[:5]:
    print(f"      {race['Constituency']}: {race['Winning Party']} won by {int(race['Vote Difference']):,} votes")

total_winner_votes = sum(int(r['Winner Votes']) for r in constituencies)
total_runner_votes = sum(int(r['Runner-up Votes']) for r in constituencies)

print(f"\n📈 VOTE TOTALS")
print(f"   Total votes for winners: {total_winner_votes:,}")
print(f"   Total votes for runners-up: {total_runner_votes:,}")
print(f"   Combined total: {(total_winner_votes + total_runner_votes):,}")

matchups = defaultdict(int)
for row in constituencies:
    if row['Runner-up Party'] != 'N/A':
        parties = tuple(sorted([row['Winning Party'], row['Runner-up Party']]))
        matchups[parties] += 1

print(f"\n🤝 MOST COMMON PARTY MATCHUPS (Top 5)")
for parties, count in sorted(matchups.items(), key=lambda x: x[1], reverse=True)[:5]:
    print(f"   {parties[0]} vs {parties[1]}: {count} constituencies")

uncontested = [r for r in constituencies if r['Runner-up'] == 'No runner-up']
if uncontested:
    print(f"\n⚠️  UNCONTESTED/SINGLE-CANDIDATE SEATS")
    print(f"   Total: {len(uncontested)}")
    for seat in uncontested:
        print(f"      {seat['Constituency']}: {seat['Winning Party']} - {seat['Winner']}")

print("\n" + "="*70)
