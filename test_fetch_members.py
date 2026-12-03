#!/usr/bin/env python3
"""
Test script to verify the updated fetch_congress_members() function.
"""

import sys
sys.path.insert(0, '.')

from download import fetch_congress_members

def test_fetch_members():
    """Test the fetch_congress_members function."""
    
    print("Testing fetch_congress_members()...")
    
    # Test House members for current congress
    print("\n1. Testing House members for Congress 118:")
    house_members = fetch_congress_members("house", 118)
    print(f"   Found {len(house_members)} House members")
    if house_members:
        print(f"   Sample member: {house_members[0].get('name', {}).get('official_full', 'N/A')}")
        print(f"   Sample term: {house_members[0].get('term', {})}")
    
    # Test Senate members for current congress
    print("\n2. Testing Senate members for Congress 118:")
    senate_members = fetch_congress_members("senate", 118)
    print(f"   Found {len(senate_members)} Senate members")
    if senate_members:
        print(f"   Sample member: {senate_members[0].get('name', {}).get('official_full', 'N/A')}")
        print(f"   Sample term: {senate_members[0].get('term', {})}")
    
    # Test with a past congress
    print("\n3. Testing House members for Congress 117:")
    house_members_117 = fetch_congress_members("house", 117)
    print(f"   Found {len(house_members_117)} House members")
    if house_members_117:
        print(f"   Sample member: {house_members_117[0].get('name', {}).get('official_full', 'N/A')}")
    
    print("\nTest completed!")

if __name__ == "__main__":
    test_fetch_members()