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
    Categorize a vote based on the roll number and issue keywords.
    
    Args:
        record: Voting record
    
    Returns:
        Tuple of (issue_category, vote_position)
    """
    roll_number = record.get("rollnumber", 0)
    cast_code = record.get("cast_code", "")
    
    # For VoteView data, we can't categorize by issue from the data alone
    # So we'll use a simplified approach based on the roll number
    # This is a placeholder - in a real implementation, you'd need bill details
    issue_category = "other"
    
    # Determine vote position based on cast_code
    vote_position = "unknown"
    if cast_code == 1:
        vote_position = "support"
    elif cast_code == 0:
        vote_position = "oppose"
    elif cast_code == 6:
        vote_position = "present"
    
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
    
    return {
        "issue_votes": dict(issue_votes),
        "ideology_scores": ideology_scores,
        "total_votes": sum(votes["support"] + votes["oppose"] for votes in issue_votes.values())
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
    
    # Prepare data for visualization
    data = []
    for member_id, analysis in ideology_report.items():
        for issue, score in analysis["ideology_scores"].items():
            data.append({
                "member_id": member_id,
                "issue": issue,
                "score": score
            })
    
    df = pd.DataFrame(data)
    
    # Create heatmap
    pivot_df = df.pivot_table(index="member_id", columns="issue", values="score")
    plt.figure(figsize=(12, 8))
    sns.heatmap(pivot_df, cmap="RdYlGn", center=0, annot=True, fmt=".1f")
    plt.title("Ideology Scores by Issue")
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "ideology_heatmap.png"))
    plt.close()
    
    # Create box plots for each issue
    for issue in KEY_ISSUES.keys():
        issue_data = df[df["issue"] == issue]
        if not issue_data.empty:
            plt.figure(figsize=(8, 6))
            sns.boxplot(x="score", data=issue_data)
            plt.title(f"Ideology Distribution - {issue.replace('_', ' ').title()}")
            plt.xlabel("Ideology Score")
            plt.tight_layout()
            plt.savefig(os.path.join(output_dir, f"{issue}_distribution.png"))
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