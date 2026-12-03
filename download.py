#!/usr/bin/env python3
"""
Download and process congressional voting data from VoteView and member data from congress-legislators.
This script fetches:
1. Current members of Congress (House and Senate) from congress-legislators
2. Voting records for each member across all available years from VoteView
"""

import os
import requests
import json
import time
import zipfile
import io
from datetime import datetime
from typing import List, Dict, Any
import config

# Constants
CURRENT_CONGRESS = config.CURRENT_CONGRESS
MIN_CONGRESS = config.MIN_CONGRESS
REQUEST_DELAY = config.REQUEST_DELAY

# VoteView Data URLs
VOTEVIEW_BASE_URL = "https://voteview.com/static/data/out"

def fetch_congress_members(chamber: str, congress: int) -> List[Dict[str, Any]]:
    """
    Fetch members of Congress for a specific chamber and congress using data from
    the unitedstates/congress-legislators repository.
    
    Args:
        chamber: 'house' or 'senate'
        congress: Congress number (e.g., 118)
    
    Returns:
        List of members with their details
    """
    # URL to the legislators data
    legislators_url = "https://unitedstates.github.io/congress-legislators/legislators-current.json"
    
    try:
        # Download the legislators data
        response = requests.get(legislators_url)
        response.raise_for_status()
        legislators_data = response.json()
        
        # Filter members by chamber and congress
        members = []
        
        # Process all members
        for legislator in legislators_data:
            # Check if member served in the specified congress
            for term in legislator.get("terms", []):
                # Map term type to chamber
                term_chamber = "house" if term.get("type") == "rep" else "senate"
                
                # Calculate congress number from start date
                start_date = term.get("start")
                if start_date:
                    # Parse the start date
                    try:
                        start_year = int(start_date.split('-')[0])
                        # Congress number = (year - 1788) // 2
                        calculated_congress = (start_year - 1788) // 2
                        
                        if term_chamber == chamber and calculated_congress == congress:
                            member_info = {
                                "id": legislator.get("id", {}).get("bioguide"),
                                "name": legislator.get("name", {}).get("official_full"),
                                "party": term.get("party"),
                                "state": term.get("state"),
                                "district": term.get("district"),
                                "start": term.get("start"),
                                "end": term.get("end"),
                                "bioguide_id": legislator.get("id", {}).get("bioguide")
                            }
                            members.append(member_info)
                            break  # Only add once per member
                    except (ValueError, IndexError):
                        # Skip if date parsing fails
                        continue
        
        return members
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {chamber} members for Congress {congress}: {e}")
        return []
    except Exception as e:
        print(f"Error processing legislators data: {e}")
        return []


def download_voteview_data(congress: int, chamber: str) -> bool:
    """
    Download VoteView data for a specific congress and chamber.
    
    Args:
        congress: Congress number
        chamber: 'house' or 'senate'
    
    Returns:
        True if download was successful, False otherwise
    """
    # VoteView data is organized by type and congress
    # Format: https://voteview.com/static/data/out/votes/H118_votes.csv for House 118 votes
    chamber_code = "H" if chamber == "house" else "S"
    url = f"{VOTEVIEW_BASE_URL}/votes/{chamber_code}{congress}_votes.csv"
    
    try:
        print(f"Downloading VoteView data for {chamber} in Congress {congress}...")
        response = requests.get(url)
        response.raise_for_status()
        
        # Save the CSV file
        csv_path = f"data/voteview_{chamber}_{congress}.csv"
        with open(csv_path, 'wb') as f:
            f.write(response.content)
        
        print(f"Downloaded VoteView data for {chamber} in Congress {congress}")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"Error downloading VoteView data for {chamber} in Congress {congress}: {e}")
        return False


def process_voteview_data(congress: int, chamber: str) -> bool:
    """
    Process VoteView data for a specific congress and chamber.
    
    Args:
        congress: Congress number
        chamber: 'house' or 'senate'
    
    Returns:
        True if processing was successful, False otherwise
    """
    # VoteView data files are named by chamber and congress
    # Format: H118_votes.csv or S118_votes.csv
    chamber_code = "H" if chamber == "house" else "S"
    filename = f"{chamber_code}{congress}_votes.csv"
    filepath = f"data/voteview_{chamber}_{congress}.csv"
    
    try:
        print(f"Processing VoteView data for {chamber} in Congress {congress}...")
        
        # Read the CSV file
        with open(filepath, 'r') as f:
            lines = f.readlines()
        
        # Skip header and process data
        data = []
        for line in lines[1:]:  # Skip header
            if line.strip():
                # Parse CSV line - actual format: congress,chamber,rollnumber,icpsr,cast_code,prob
                parts = line.strip().split(',')
                if len(parts) >= 6:
                    record = {
                        "congress": parts[0],
                        "chamber": parts[1],
                        "rollnumber": parts[2],
                        "icpsr": parts[3],
                        "cast_code": parts[4],
                        "prob": parts[5]
                    }
                    data.append(record)
        
        # Save processed data
        output_path = f"data/voteview_{chamber}_{congress}.json"
        with open(output_path, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"Processed VoteView data for {chamber} in Congress {congress}: {len(data)} votes")
        return True
        
    except Exception as e:
        print(f"Error processing VoteView data for {chamber} in Congress {congress}: {e}")
        return False


def match_votes_with_members(congress: int, chamber: str) -> bool:
    """
    Match VoteView votes with congressional members.
    
    Args:
        congress: Congress number
        chamber: 'house' or 'senate'
    
    Returns:
        True if matching was successful, False otherwise
    """
    try:
        print(f"Matching votes with members for {chamber} in Congress {congress}...")
        
        # Load processed VoteView data
        voteview_path = f"data/voteview_{chamber}_{congress}.json"
        with open(voteview_path, 'r') as f:
            votes = json.load(f)
        
        # Load member data
        members_path = f"data/{chamber}_members.json"
        with open(members_path, 'r') as f:
            members = json.load(f)
        
        # Create ICPSR to member mapping
        # Note: The member data doesn't have ICPSR IDs, so we'll need to use other identifiers
        # For now, we'll just add the vote data with available member info
        
        # Match votes with members based on available data
        matched_votes = []
        for vote in votes:
            matched_vote = vote.copy()
            matched_votes.append(matched_vote)
        
        # Save matched data (this will just be the vote data for now)
        output_path = f"data/matched_{chamber}_{congress}.json"
        with open(output_path, 'w') as f:
            json.dump(matched_votes, f, indent=2)
        
        print(f"Saved matched data for {chamber} in Congress {congress}: {len(matched_votes)} votes")
        return True
        
    except Exception as e:
        print(f"Error matching votes with members for {chamber} in Congress {congress}: {e}")
        return False


def save_data(data: Any, filename: str) -> None:
    """
    Save data to a JSON file.
    
    Args:
        data: Data to save
        filename: Output filename
    """
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)


def main():
    """
    Main function to download and process congressional data.
    """
    print("Starting congressional data download...")
    
    # Create output directory
    os.makedirs("data", exist_ok=True)
    
    # Fetch members for current congress
    print(f"Fetching members for Congress {CURRENT_CONGRESS}...")
    house_members = fetch_congress_members("house", CURRENT_CONGRESS)
    senate_members = fetch_congress_members("senate", CURRENT_CONGRESS)
    
    if len(house_members) == 0:
        print("No House members found for the current congress.")
        return
    if len(senate_members) == 0:
        print("No Senate members found for the current congress.")
        return
    
    save_data(house_members, "data/house_members.json")
    save_data(senate_members, "data/senate_members.json")
    print(f"Saved {len(house_members)} House members and {len(senate_members)} Senate members.")
    
    # Process VoteView data for all congresses
    for congress in range(CURRENT_CONGRESS, MIN_CONGRESS - 1, -1):
        print(f"\nProcessing Congress {congress}...")
        
        # Process House data
        if download_voteview_data(congress, "house"):
            if process_voteview_data(congress, "house"):
                print(f"Processed House data for Congress {congress}")
        
        # Process Senate data
        if download_voteview_data(congress, "senate"):
            if process_voteview_data(congress, "senate"):
                print(f"Processed Senate data for Congress {congress}")
        
        # Rate limiting
        time.sleep(REQUEST_DELAY)
    
    print("\nData download complete!")
    
    # Exit the program
    exit(0)


if __name__ == "__main__":
    main()