#!/usr/bin/env python3
"""
Test script to verify the functionality of the analysis tools.
"""

import json
import os
from download import fetch_congress_members, fetch_voting_records, fetch_bill_details
from analyze import categorize_vote, analyze_member_votes

def test_download_functions():
    """
    Test the download functions.
    """
    print("Testing download functions...")
    
    # Test fetching members
    house_members = fetch_congress_members("house", 118)
    senate_members = fetch_congress_members("senate", 118)
    
    print(f"Fetched {len(house_members)} House members and {len(senate_members)} Senate members")
    
    # Test fetching voting records (using first member as example)
    if house_members:
        member_id = house_members[0].get("govtrack_id")
        if member_id:
            voting_records = fetch_voting_records(member_id, 118)
            print(f"Fetched {len(voting_records)} voting records for member {member_id}")
    
    # Test fetching bill details (using first record as example)
    if house_members:
        member_id = house_members[0].get("govtrack_id")
        if member_id:
            voting_records = fetch_voting_records(member_id, 118)
            if voting_records and "bill" in voting_records[0]:
                bill_id = voting_records[0]["bill"]
                bill_details = fetch_bill_details(bill_id)
                print(f"Fetched bill details for {bill_id}")
    
    print("Download functions test completed.\n")

def test_analysis_functions():
    """
    Test the analysis functions.
    """
    print("Testing analysis functions...")
    
    # Create a mock voting record
    mock_record = {
        "vote": "Yea",
        "bill_details": {
            "title": "A bill about abortion rights"
        }
    }
    
    # Test categorize_vote
    issue_category, vote_position = categorize_vote(mock_record)
    print(f"Mock record categorized as: {issue_category}, {vote_position}")
    
    # Create mock voting records for analysis
    mock_records = [
        {
            "vote": "Yea",
            "bill_details": {
                "title": "A bill about abortion rights"
            }
        },
        {
            "vote": "Nay",
            "bill_details": {
                "title": "A bill about gun control"
            }
        },
        {
            "vote": "Yea",
            "bill_details": {
                "title": "A bill about climate change"
            }
        }
    ]
    
    # Test analyze_member_votes
    analysis = analyze_member_votes(mock_records)
    print(f"Analysis results: {analysis}")
    
    print("Analysis functions test completed.\n")

def main():
    """
    Main test function.
    """
    print("Starting test suite...")
    print("="*60)
    
    test_download_functions()
    test_analysis_functions()
    
    print("="*60)
    print("Test suite completed!")

if __name__ == "__main__":
    main()