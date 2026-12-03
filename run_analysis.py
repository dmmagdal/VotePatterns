#!/usr/bin/env python3
"""
Main script to run the entire analysis pipeline.
"""

import subprocess
import sys
import json
import os

from download import match_votes_with_members

def run_script(script_name):
    """
    Run a Python script and handle errors.
    
    Args:
        script_name: Name of the script to run (without .py extension)
    """
    try:
        print(f"\n{'='*60}")
        print(f"Running {script_name}.py")
        print('='*60)
        result = subprocess.run([sys.executable, f"{script_name}.py"], check=True)
        return result
    except subprocess.CalledProcessError as e:
        print(f"Error running {script_name}.py: {e}")
        sys.exit(1)

def match_data():
    """
    Match votes with members before analysis.
    """
    print("\n" + "="*60)
    print("Matching Votes with Members")
    print("="*60)
    
    # Match House data
    success = match_votes_with_members(congress=118, chamber='house')
    if not success:
        print("Error matching House votes")
        sys.exit(1)
    
    # Match Senate data
    success = match_votes_with_members(congress=118, chamber='senate')
    if not success:
        print("Error matching Senate votes")
        sys.exit(1)
    
    print("\nVote matching complete!")

def main():
    """
    Main function to run the analysis pipeline.
    """
    print("Starting Congressional Voting Patterns Analysis Pipeline")
    
    # Match votes with members
    match_data()
    
    # Run analysis script
    run_script("analyze")
    
    print("\n" + "="*60)
    print("Analysis Pipeline Complete!")
    print("="*60)
    print("\nResults saved to:")
    print("- Data files: data/ directory")
    print("- Analysis report: reports/ideology_report.json")
    print("- Visualizations: reports/ directory")

if __name__ == "__main__":
    main()