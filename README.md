# Congressional Voting Patterns Analysis

This project analyzes voting patterns of US politicians in Congress (House and Senate) to identify ideological tendencies.

## Features

- Downloads congressional member data and voting records
- Analyzes voting patterns on key issues
- Identifies ideological tendencies beyond party lines
- Generates visual reports

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Download Data

Run the download script to fetch congressional data:
```bash
python download.py
```

This will:
- Fetch current members of Congress (House and Senate)
- Download voting records for all available congresses
- Enrich voting records with bill details
- Save data to the `data/` directory

### Analyze Voting Patterns

Run the analysis script to identify ideological tendencies:
```bash
python analyze.py
```

This will:
- Load voting data from downloaded files
- Analyze voting patterns on key issues
- Generate an ideology report
- Create visualizations in the `reports/` directory

## Data Sources

- GovTrack: https://www.govtrack.us/developers
- Congress.gov: https://www.congress.gov/developers

## Output

- `data/`: Contains raw voting data
- `reports/`: Contains analysis results and visualizations
  - `ideology_report.json`: Detailed ideology scores for each member
  - Visualizations showing ideology distributions

## Key Issues Tracked

The analysis tracks voting patterns on these key issues:
- Abortion
- Gun control
- Climate change
- Healthcare
- Taxes
- Immigration
- Criminal justice
- LGBTQ rights
- Military
- Education

## Customization

To add more issues to track:
1. Edit the `KEY_ISSUES` dictionary in `analyze.py`
2. Add new keywords that identify bills related to your issue

## License

This project is open source. See LICENSE for details.
