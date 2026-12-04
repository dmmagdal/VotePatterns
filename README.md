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

## Data Sources

- Voteview: https://voteview.com/
- GovTrack: https://www.govtrack.us/developers
- Congress.gov: https://www.congress.gov/developers

## Output

- `data/`: Contains raw voting data

## License

This project is open source. See LICENSE for details.
