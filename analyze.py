#!/usr/bin/env python3
"""
Analyze congressional voting patterns to identify ideological tendencies.
This script:
1. Loads voting data from downloaded files
2. Analyzes voting patterns on key issues
3. Identifies ideological tendencies for each member
4. Generates reports and visualizations
"""

import json
import os
from collections import defaultdict
from typing import List, Dict, Any, Tuple
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Key issues to track (expand as needed)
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


def load_voting_data(data_dir: str = "data") -> Dict[str, List[Dict[str, Any]]]:
    """
    Load voting data from JSON files.
    
    Args:
        data_dir: Directory containing voting data files
    
    Returns:
        Dictionary mapping member IDs to their voting records
    """
    voting_data = defaultdict(list)
    
    # Look for matched data files
    for filename in os.listdir(data_dir):
        if filename.startswith("matched_") and filename.endswith(".json"):
            filepath = os.path.join(data_dir, filename)
            with open(filepath, 'r') as f:
                records = json.load(f)
                # Use chamber and congress as key
                key = filename.replace("matched_", "").replace(".json", "")
                voting_data[key] = records
    
    return voting_data


def categorize_vote(record: Dict[str, Any]) -> Tuple[str, str]:
    """
    Categorize a vote based on the bill description and issue keywords.
    
    Args:
        record: Voting record
        
    Returns:
        Tuple of (issue_category, vote_position)
    """
    cast_code = record.get("cast_code", "")
    
    # Get bill description from record (should be added during matching)
    vote_desc = record.get("vote_desc", "").lower()
    
    # Categorize by issue based on description
    issue_category = "other"
    for issue, keywords in KEY_ISSUES.items():
        if any(keyword in vote_desc for keyword in keywords):
            issue_category = issue
            break
    
    # Determine vote position based on cast_code
    # Cast codes from VoteView:
    # 1 = Yea, 2 = Nay, 3 = Present, 4 = Not Voting, 5 = Announced, 6 = Pair
    # We've also seen 7 and 9 in the data
    vote_position = "unknown"
    if cast_code == "1":
        vote_position = "support"
    elif cast_code == "2":
        vote_position = "oppose"
    elif cast_code in ["3", "4", "5", "6", "7", "9"]:
        vote_position = "unknown"
    
    return issue_category, vote_position


def analyze_member_votes(voting_records: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Analyze voting records for a single member.
    
    Args:
        voting_records: List of voting records
        
    Returns:
        Dictionary with analysis results
    """
    issue_votes = defaultdict(lambda: {"support": 0, "oppose": 0, "unknown": 0})
    
    for record in voting_records:
        issue_category, vote_position = categorize_vote(record)
        issue_votes[issue_category][vote_position] += 1
    
    # Calculate ideological scores
    ideology_scores = {}
    for issue, votes in issue_votes.items():
        support = votes["support"]
        oppose = votes["oppose"]
        total = support + oppose
        
        if total > 0:
            # Score ranges from -1 (fully opposing) to 1 (fully supporting)
            score = (support - oppose) / total
            ideology_scores[issue] = score
    
    # Count total votes by position
    total_support = sum(votes["support"] for votes in issue_votes.values())
    total_oppose = sum(votes["oppose"] for votes in issue_votes.values())
    total_unknown = sum(votes["unknown"] for votes in issue_votes.values())
    
    return {
        "issue_votes": dict(issue_votes),
        "ideology_scores": ideology_scores,
        "total_votes": total_support + total_oppose + total_unknown,
        "vote_positions": {
            "support": total_support,
            "oppose": total_oppose,
            "unknown": total_unknown
        }
    }


def generate_ideology_report(voting_data: Dict[str, List[Dict[str, Any]]]) -> Dict[str, Any]:
    """
    Generate a comprehensive ideology report for all chambers/congresses.
    
    Args:
        voting_data: Dictionary mapping chamber_congress to voting records
    
    Returns:
        Dictionary with aggregated analysis results
    """
    chamber_analysis = {}
    
    for chamber_congress, records in voting_data.items():
        analysis = analyze_member_votes(records)
        chamber_analysis[chamber_congress] = analysis
    
    return chamber_analysis


def visualize_ideology_scores(ideology_report: Dict[str, Any], output_dir: str = "reports") -> None:
    """
    Generate visualizations of ideology scores.
    
    Args:
        ideology_report: Report from generate_ideology_report
        output_dir: Directory to save visualizations
    """
    os.makedirs(output_dir, exist_ok=True)
    
    # Prepare data for visualization - we have chamber/congress level data
    data = []
    for chamber_congress, analysis in ideology_report.items():
        for issue, votes in analysis.get("issue_votes", {}).items():
            data.append({
                "chamber_congress": chamber_congress,
                "issue": issue,
                "support": votes.get("support", 0),
                "oppose": votes.get("oppose", 0),
                "unknown": votes.get("unknown", 0)
            })
    
    if not data:
        print("No data to visualize - skipping visualizations")
        return
    
    df = pd.DataFrame(data)
    
    # Create stacked bar chart of votes by issue
    plt.figure(figsize=(12, 8))
    
    # Group by chamber_congress and issue
    grouped = df.groupby(["chamber_congress", "issue"]).sum().reset_index()
    
    # Create a bar for each issue
    issues = df["issue"].unique()
    positions = range(len(issues))
    
    for i, chamber_congress in enumerate(df["chamber_congress"].unique()):
        chamber_df = grouped[grouped["chamber_congress"] == chamber_congress]
        
        # Plot support, oppose, and unknown votes
        plt.bar([p + i*0.3 for p in positions], chamber_df[chamber_df["issue"] == issues[0]]["support"], width=0.2, label=f"{chamber_congress} Support")
        plt.bar([p + i*0.3 + 0.1 for p in positions], chamber_df[chamber_df["issue"] == issues[0]]["oppose"], width=0.2, label=f"{chamber_congress} Oppose")
        plt.bar([p + i*0.3 + 0.2 for p in positions], chamber_df[chamber_df["issue"] == issues[0]]["unknown"], width=0.2, label=f"{chamber_congress} Unknown")
    
    plt.title("Votes by Issue and Chamber/Congress")
    plt.xlabel("Issue")
    plt.ylabel("Number of Votes")
    plt.xticks([p + 0.15 for p in range(len(issues))], issues)
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "votes_by_issue.png"))
    plt.close()
    
    # Create pie chart of vote positions
    plt.figure(figsize=(10, 6))
    total_support = df["support"].sum()
    total_oppose = df["oppose"].sum()
    total_unknown = df["unknown"].sum()
    
    plt.pie([total_support, total_oppose, total_unknown], 
            labels=["Support", "Oppose", "Unknown"],
            autopct='%1.1f%%')
    plt.title("Overall Vote Positions Distribution")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "vote_positions_pie.png"))
    plt.close()
    
    print(f"Visualizations saved to {output_dir}")


def main():
    """
    Main analysis function.
    """
    print("Starting voting pattern analysis...")
    
    # Load voting data
    print("Loading voting data...")
    voting_data = load_voting_data()
    print(f"Loaded voting data for {len(voting_data)} chambers/congresses")
    
    # Generate ideology report
    print("Generating ideology report...")
    ideology_report = generate_ideology_report(voting_data)
    
    # Save report
    with open("reports/ideology_report.json", 'w') as f:
        json.dump(ideology_report, f, indent=2)
    print("Saved ideology report to reports/ideology_report.json")
    
    # Generate visualizations
    print("Generating visualizations...")
    visualize_ideology_scores(ideology_report)
    
    print("Analysis complete!")


if __name__ == "__main__":
    main()