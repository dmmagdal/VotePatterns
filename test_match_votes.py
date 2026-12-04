#!/usr/bin/env python3
"""Test script to verify the match_votes_with_members function."""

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
    success = match_votes_with_members(118, 'house')
    
    if success:
        print("✓ Successfully matched votes with members for House 118")
        
        # Verify the output file was created
        output_path = "data/matched_house_118.json"
        if os.path.exists(output_path):
            print(f"✓ Output file created: {output_path}")
            
            # Check a sample of the data
            with open(output_path, 'r') as f:
                data = json.load(f)
            
            print(f"✓ Matched {len(data)} votes")
            
            # Check if bill descriptions are included
            if len(data) > 0:
                sample = data[0]
                has_desc = 'vote_desc' in sample and sample['vote_desc']
                has_question = 'vote_question' in sample and sample['vote_question']
                has_bill = 'bill_number' in sample and sample['bill_number']
                
                print(f"✓ Sample vote has:")
                print(f"  - Bill number: {has_bill}")
                print(f"  - Vote description: {has_desc}")
                print(f"  - Vote question: {has_question}")
                
                if has_desc:
                    print(f"  - Description preview: {sample['vote_desc'][:100]}...")
        else:
            print(f"✗ Output file not found: {output_path}")
            return False
    else:
        print("✗ Failed to match votes with members")
        return False
    
    return True

if __name__ == "__main__":
    success = test_match_votes()
    sys.exit(0 if success else 1)
