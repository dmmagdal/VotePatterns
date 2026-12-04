# Project Documentation

## Overview

This project analyzes voting patterns of US politicians in Congress (House and Senate) to identify ideological tendencies beyond traditional party lines. The system identifies individual hot-button issues for each representative and senator.

## File Structure

```
congressional-analysis/
├── download.py              # Main data download script
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
└── data/                    # Downloaded data directory
    ├── house_members.json   # House member data
    ├── senate_members.json  # Senate member data
    └── votes_*.json         # Voting records
```

## Data Flow

1. **Data Collection** (`download.py`)
   - Fetches current members of Congress
   - Downloads voting records across all available congresses
   - Enriches records with bill details
   - Saves data to JSON files

## Key Features

### Data Sources

The project uses two primary data sources:

1. **Congress Legislators Data** - Provides information about current members of Congress
   - Source: `https://unitedstates.github.io/congress-legislators/legislators-current.json`
   - No API key required
   - Returns current members of House and Senate with biographical and term information

2. **VoteView** - Provides historical voting records for members of Congress
   - Source: `https://voteview.com/past_data`
   - No API key required
   - Returns voting history for each member across multiple congresses

#### VoteView Data Download Strategy

The project downloads VoteView data individually by congress and chamber rather than using bulk downloads. This approach was chosen for several reasons:

**Advantages of Individual Downloads:**
- **Granular Control**: Process specific congresses/chambers independently
- **Better Error Handling**: Failures don't stop the entire download process
- **Progress Tracking**: Can see which congresses/chambers completed successfully
- **Selective Reprocessing**: Can re-run specific congresses if needed
- **Maintainability**: Easier to debug and maintain
- **Storage Efficiency**: Only download what you need

**Bulk Download Alternative:**
VoteView also offers bulk download options at [https://voteview.com/past_data](https://voteview.com/past_data). The bulk downloads would be faster but have limitations:
- All-or-nothing approach (download ALL data at once)
- Much larger file sizes (gigabytes vs megabytes)
- Requires additional parsing to separate by congress/chamber
- Harder to process incrementally
- More wasteful if only recent congresses are needed

**Known Limitations:**
VoteView only provides data for congresses 99 and above (approximately 1985-present). Attempting to download data for congresses below 99 will result in 404 errors. This is a limitation of the VoteView data source itself, not the download script.

**Current Implementation:**
The script downloads data using URLs in the format:
```
https://voteview.com/static/data/out/votes/H{congress}_votes.csv
https://voteview.com/static/data/out/votes/S{congress}_votes.csv
```
Where H=House and S=Senate, and {congress} is the congress number (e.g., 118).

## Running the Analysis

### Quick Start
```bash
# Install dependencies
pip install -r requirements.txt

# Run full analysis
python run_analysis.py
```

### Manual Steps
```bash
# Download data only
python download.py
```

## Troubleshooting

### API Rate Limiting
- The system includes a delay between requests
- Adjust `REQUEST_DELAY` in `config.py` if needed
- Consider using the fallback scraper for large downloads

### Missing Data
- Some older congresses may have incomplete data
- The system skips missing records automatically
- Check the console output for warnings

## Future Enhancements

1. **Enhanced Issue Detection**: Use NLP to categorize bills automatically
2. **Historical Trends**: Track ideology changes over time
3. **Comparison Tools**: Compare members side-by-side
4. **Interactive Dashboard**: Web interface for exploring results
5. **Export Formats**: CSV, Excel, and database outputs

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

**Note**: Jupyter Notebook is installed via pip in the conda environment. If you encounter any issues with Jupyter, ensure that:
- The environment is activated before launching Jupyter
- You have the latest version of Jupyter installed
- Your web browser supports modern JavaScript

For more information on using Jupyter Notebook, see the [official documentation](https://jupyter.org/documentation).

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

Last updated: November 2026
