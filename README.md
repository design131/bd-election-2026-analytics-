# Bangladesh National Election 2026 - Data Scraper & Analysis

A Python-based web scraper and analysis toolkit for extracting and analyzing results from the Bangladesh National Election 2026.

## 📊 Overview

This project scrapes election data from [The Daily Star](https://www.thedailystar.net/news/national-election-2026) and provides comprehensive analysis of:
- Winner and runner-up candidates for all 300 constituencies
- Vote counts and margins of victory
- Party performance across divisions and districts
- Close races and landslide victories

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or create project directory:**
```bash
mkdir bd_election_analysis
cd bd_election_analysis
```

2. **Create virtual environment (recommended):**
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# OR on Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install requests beautifulsoup4
```

## 📁 Project Structure

```
bd_election_analysis/
├── election_scraper.py          # Main scraper script
├── analyze_results.py           # General election analysis
├── close_races_by_party.py      # Close races grouped by party
├── bd_election_2026_results.csv # Output CSV file (generated)
└── README.md                    # This file
```

## 🔧 Usage

### 1. Scrape Election Data

Run the main scraper to download and extract all constituency results:

```bash
python3 election_scraper.py
```

**Output:** `bd_election_2026_results.csv` containing 300 constituencies with:
- Constituency name, district, and division
- Winner and runner-up candidate names
- Party affiliations
- Vote counts
- Vote differences
- Total candidates per constituency

### 2. Run General Analysis

Get comprehensive statistics and insights:

```bash
python3 analyze_results.py
```

**Provides:**
- Total seats won by each party
- Runner-up positions by party
- Performance breakdown by division
- Closest races (vote difference < 10,000)
- Landslide victories (vote difference > 100,000)
- Most common party matchups
- Uncontested seats

### 3. Analyze Close Races by Party

View close races organized by winning party:

```bash
python3 close_races_by_party.py
```

**Shows:**
- All races with margins under 10,000 votes
- Grouped and sorted by winning party
- Summary statistics with average margins

## 📈 Sample Results

### Overall Statistics
- **Total Constituencies:** 300
- **BNP:** 148 seats (49.3%)
- **Bangladesh Jamaat-e-Islami:** 124 seats (41.3%)
- **Others:** 28 seats (9.4%)

### Closest Race
**Madaripur 1:** Bangladesh Khilafat Majlis beat BNP by just **385 votes**

### Biggest Landslide
**Rajbari 2:** BNP won by **169,955 votes**

## 📋 CSV Format

The generated CSV file includes the following columns:

| Column | Description |
|--------|-------------|
| Constituency | Constituency name (e.g., "Dhaka 1") |
| District | District name |
| Division | Division name |
| Winner | Winning candidate name |
| Winning Party | Winner's party affiliation |
| Winner Votes | Total votes received by winner |
| Runner-up | Runner-up candidate name |
| Runner-up Party | Runner-up's party affiliation |
| Runner-up Votes | Total votes received by runner-up |
| Vote Difference | Margin of victory |
| Total Candidates | Number of candidates in constituency |

## 🛠️ Technical Details

### How It Works

1. **Web Scraping:**
   - Fetches HTML from The Daily Star election page
   - Extracts embedded Drupal JSON containing election data
   - Parses constituency information and candidate details

2. **Data Processing:**
   - Sorts candidates by vote count
   - Identifies winners and runners-up
   - Calculates vote differences
   - Filters out candidates with zero votes

3. **Analysis:**
   - Aggregates results by party and division
   - Identifies statistical outliers (close races, landslides)
   - Calculates party matchup frequencies

### Data Source

All data is scraped from:
```
https://www.thedailystar.net/news/national-election-2026
```

**Note:** This is real-time data. Results may update as the election progresses.

## 🔍 Analysis Examples

### Find constituencies where BNP won by less than 2,000 votes:

```bash
grep "BNP" bd_election_2026_results.csv | awk -F',' '$11 < 2000 {print $1, $11}'
```

### Count wins by division:

```bash
python3 -c "
import csv
from collections import defaultdict
wins = defaultdict(lambda: defaultdict(int))
with open('bd_election_2026_results.csv') as f:
    for row in csv.DictReader(f):
        wins[row['Division']][row['Winning Party']] += 1
for div, parties in sorted(wins.items()):
    print(f'\n{div}:')
    for party, count in sorted(parties.items(), key=lambda x: x[1], reverse=True):
        print(f'  {party}: {count}')
"
```

## 🤝 Contributing

Feel free to submit issues or pull requests for:
- Additional analysis scripts
- Data visualization tools
- Export formats (JSON, Excel, etc.)
- Bug fixes and improvements

## 📝 License

This project is for educational and research purposes. Please respect The Daily Star's terms of service when scraping their website.

## ⚠️ Disclaimer

- This scraper is designed for the specific structure of The Daily Star's election page as of February 2026
- Website structure changes may require script updates
- Always verify critical data with official election commission sources
- Use responsibly and respect rate limits

## 📞 Troubleshooting

### "Drupal JSON not found!" error
- The website structure may have changed
- Check if the URL is still accessible
- Verify your internet connection

### Empty CSV file (0 rows)
- The data structure may have been updated
- Check the debug output from the scraper
- The constituency data key may have changed

### Import errors
- Ensure all dependencies are installed: `pip install requests beautifulsoup4`
- Verify you're using Python 3.7+

## 🔄 Updates

To re-scrape fresh data (e.g., as votes are still being counted):

```bash
# Remove old data
rm bd_election_2026_results.csv

# Run scraper again
python3 election_scraper.py

# Run analysis
python3 analyze_results.py
python3 close_races_by_party.py
```

## 📚 Further Analysis Ideas

- Create division-wise vote share pie charts
- Map constituencies by margin of victory
- Analyze voter turnout patterns
- Compare urban vs rural performance
- Track swing constituencies from previous elections
- Generate party performance heat maps

---

**Last Updated:** February 2026  
**Data Source:** The Daily Star  
**Total Constituencies:** 300
