# Congressional Voting Patterns Analysis

This project analyzes voting patterns of US politicians in Congress (House and Senate) to identify ideological tendencies.

## Features

- Downloads congressional member data and voting records
- Analyzes voting patterns on key issues
- Identifies ideological tendencies beyond party lines
- Generates visual reports
- Jupyter Notebook support for interactive data exploration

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
- Fetch current members of Congress (House and Senate) from congress-legislators
- Download voting records for all available congresses from VoteView
- Save data to the `data/` directory

## Data Sources

- VoteView: https://voteview.com/
- Congress Legislators: https://unitedstates.github.io/congress-legislators/

## Output

- `data/`: Contains raw voting data

## Jupyter Notebook Support

This project includes Jupyter Notebook support for interactive data exploration and visualization. Launch Jupyter with:

```bash
jupyter notebook
```

Or use Jupyter Lab for a more advanced interface:

```bash
jupyter lab
```

## License

This project is open source. See LICENSE for details.
