# Configuration file for Congressional Voting Patterns Analysis

# API Keys
PROPUBLICA_API_KEY = "YOUR_API_KEY"  # Replace with your ProPublica API key

# Congress Settings
CURRENT_CONGRESS = 118  # Current Congress number
MIN_CONGRESS = 103  # Minimum Congress number to fetch

# Data Directories
DATA_DIR = "data"
REPORTS_DIR = "reports"

# Key Issues to Track
KEY_ISSUES = {
    "abortion": ["abortion", "reproductive", "women's health"],
    "gun_control": ["gun", "firearm", "second amendment"],
    "climate": ["climate", "environment", "carbon", "green new deal"],
    "healthcare": ["healthcare", "medicare", "medicaid", "aca", "obamacare"],
    "taxes": ["tax", "revenue", "irs", "budget"],
    "immigration": ["immigration", "border", "daca", "visa"],
    "criminal_justice": ["criminal justice", "police", "prison", "sentencing"],
    "lgbtq": ["lgbt", "same-sex", "marriage", "transgender"],
    "military": ["military", "defense", "pentagon", "veterans"],
    "education": ["education", "student", "school", "teacher"],
}

# Rate Limiting
REQUEST_DELAY = 0.5  # Delay between API requests in seconds
MAX_RETRIES = 3  # Maximum number of retries for failed requests
