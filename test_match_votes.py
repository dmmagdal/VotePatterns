#!/usr/bin/env python3
"""
Test script to verify the match_votes_with_members function.
"""

import json
import os
import sys

# Add the project directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from download import match_votes_with_members

def test_match_votes():
    """Test the match_votes_with_members function."""
    print("Testing match_votes_with_members function...")
    
    # Test with House data for Congress 118
    result = match_votes_with_members(congress=118, chamber='house')
    
    if result:
        print("✓ Matching function executed successfully")
        
        # Verify the output file was created
        output_path = "data/matched_house_118.json"
        if os.path.exists(output_path):
            print(f"✓ Output file created: {output_path}")
            
            # Check the content
            with open(output_path, 'r') as f:
                data = json.load(f)
            
            print(f"✓ Matched votes count: {len(data)}")
            
            if len(data) > 0:
                print("✓ Sample vote data:")
                sample = data[0]
                print(f"  - Congress: {sample.get('congress', 'N/A')}")
                print(f"  - Chamber: {sample.get('chamber', 'N/A')}")
                print(f"  - Roll Number: {sample.get('rollnumber', 'N/A')}")
                print(f"  - ICPSR: {sample.get('icpsr', 'N/A')}")
                print(f"  - Cast Code: {sample.get('cast_code', 'N/A')}")
                print(f"  - Prob: {sample.get('prob', 'N/A')}")
            
            return True
        else:
            print(f"✗ Output file not found: {output_path}")
            return False
    else:
        print("✗ Matching function failed")
        return False

if __name__ == "__main__":
    success = test_match_votes()
    sys.exit(0 if success else 1)
