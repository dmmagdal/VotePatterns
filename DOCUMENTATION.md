# Project Documentation

## Overview

This project analyzes voting patterns of US politicians in Congress (House and Senate) to identify ideological tendencies beyond traditional party lines. The system identifies individual hot-button issues for each representative and senator.

## File Structure

```
congressional-analysis/
├── download.py              # Main data download script
├── config.py                # Configuration file
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
└── data/                    # Downloaded data directory
    ├── all_rollcalls.csv    # Roll call data from VoteView
    ├── all_votes.csv        # Voting records from VoteView
    ├── all_members.csv      # Member data from VoteView
    ├── committees-historical.json  # Historical committee data
    ├── legislators-current.json      # Current legislator data
    └── committee-membership-current.json  # Current committee membership data
```

## Data Flow

1. **Data Collection** (`download.py`)
   - Fetches current members of Congress from congress-legislators
   - Downloads voting records across all available congresses from VoteView
   - Saves data to CSV and JSON files

## Key Features

### Data Sources

The project uses two primary data sources:

1. **Congress Legislators Data** - Provides information about current members of Congress
   - Source: `https://unitedstates.github.io/congress-legislators/legislators-current.json`
   - No API key required
   - Returns current members of House and Senate with biographical and term information

2. **VoteView** - Provides historical voting records for members of Congress
   - Source: `https://voteview.com/static/data/out`
   - No API key required
   - Returns voting history for each member across multiple congresses

### Current Implementation:

The script downloads data using the following URLs:
- `https://voteview.com/static/data/out/rollcalls/HSall_rollcalls.csv`
- `https://voteview.com/static/data/out/votes/HSall_votes.csv`
- `https://voteview.com/static/data/out/members/HSall_members.csv`
- `https://unitedstates.github.io/congress-legislators/committees-historical.json`
- `https://unitedstates.github.io/congress-legislators/legislators-current.json`
- `https://unitedstates.github.io/congress-legislators/committee-membership-current.json`

## Running the Analysis

### Quick Start
```bash
# Install dependencies
pip install -r requirements.txt

# Run data download
python download.py
```

## Jupyter Notebook Support

This project includes Jupyter Notebook support for interactive data exploration and visualization. Jupyter Notebook is installed as a dependency and can be used to:

1. **Explore data interactively** - Load and examine the downloaded voting data
2. **Create custom visualizations** - Build interactive charts and graphs
3. **Test analysis algorithms** - Experiment with different analysis approaches
4. **Generate reports** - Create shareable reports with executable code

To use Jupyter Notebook:

```bash
# Launch Jupyter Notebook
jupyter notebook

# Or launch Jupyter Lab (more advanced interface)
jupyter lab
```

The notebook will open in your default web browser. You can then create new notebooks or open existing ones to work with the congressional data.

**Note**: Jupyter Notebook is installed via pip in the environment. If you encounter any issues with Jupyter, ensure that:
- The environment is activated before launching Jupyter
- You have the latest version of Jupyter installed
- Your web browser supports modern JavaScript

For more information on using Jupyter Notebook, see the [official documentation](https://jupyter.org/documentation).

## Configuration

The project uses a `config.py` file to manage settings:

- **API Keys**: Configuration for any required API keys
- **Congress Settings**: Current and minimum congress numbers to fetch
- **Data Directories**: Paths for data and reports storage
- **Key Issues**: List of issues to track with associated keywords
- **Rate Limiting**: Settings for request delays and retries

## Future Enhancements

1. **Enhanced Issue Detection**: Use NLP to categorize bills automatically
2. **Historical Trends**: Track ideology changes over time
3. **Comparison Tools**: Compare members side-by-side
4. **Interactive Dashboard**: Web interface for exploring results
5. **Export Formats**: CSV, Excel, and database outputs

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request

## Support

For issues or questions:
1. Check the documentation
2. Review the test suite
3. Create an issue on GitHub

---

Last updated: December 2026
