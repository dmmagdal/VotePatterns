#!/usr/bin/env python3
"""
Download and process congressional voting data from VoteView and member data from congress-legislators.
This script fetches:
1. Current members of Congress (House and Senate) from congress-legislators
2. Voting records for each member across all available years from VoteView
"""

from datetime import datetime
import json
import os
import requests
from typing import List, Dict, Any


# Data URLs.
VOTEVIEW_BASE_URL = "https://voteview.com/static/data/out"
UNITEDSTATES_BASE_URL = "https://unitedstates.github.io/congress-legislators"


def download_file(url: str, output_path: str) -> bool:
	"""
	Download a file from the specified URL and save it to the given output path.
	
	Args:
		url: The URL of the CSV file to download.
		output_path: The local path to save the downloaded CSV file.
	
	Returns:
		True if download was successful, False otherwise
	"""
	# Check whether the url contains a file that ends in either .csv or .json.
	if not (url.endswith(".csv") or url.endswith(".json")):
		print(f"Unsupported file type for URL: {url}")
		return False

	try:
		response = requests.get(url)
		response.raise_for_status()
		
		with open(output_path, 'wb') as f:
			f.write(response.content)
		
		print(f"Successfully downloaded {output_path}")
		return True
	except Exception as e:
		print(f"Error downloading {url}: {e}")
		return False


def download_voteview_data(data_dir: str) -> bool:
	"""
	Download all VoteView data (rollcalls and votes).
	
	Args:
		data_dir: The directory to save the downloaded data.
	
	Returns:
		True if all downloads were successful, False otherwise
	"""

	os.makedirs(data_dir, exist_ok=True)
	
	success = True
	success &= download_file(f"{VOTEVIEW_BASE_URL}/rollcalls/HSall_rollcalls.csv", f"{data_dir}/all_rollcalls.csv")
	success &= download_file(f"{VOTEVIEW_BASE_URL}/votes/HSall_votes.csv", f"{data_dir}/all_votes.csv")
	success &= download_file(f"{VOTEVIEW_BASE_URL}/members/HSall_members.csv", f"{data_dir}/all_members.csv")

	# https://voteview.com/static/data/out/members/HSall_members.csv
	# https://voteview.com/static/data/out/votes/HSall_votes.csv
	# https://voteview.com/static/data/out/rollcalls/HSall_rollcalls.csv
	
	return success


def download_unitedstates_data(data_dir: str) -> bool:
	"""
	Download current members of Congress from congress-legislators.
	
	Args:
		data_dir: The directory to save the downloaded member data.
	
	Returns:
		True if download was successful, False otherwise
	"""
	os.makedirs(data_dir, exist_ok=True)

	success = True
	success &= download_file(f"{UNITEDSTATES_BASE_URL}/committees-historical.json", f"{data_dir}/committees-historical.json")
	success &= download_file(f"{UNITEDSTATES_BASE_URL}/legislators-current.json", f"{data_dir}/legislators-current.json")
	success &= download_file(f"{UNITEDSTATES_BASE_URL}/committee-membership-current.json", f"{data_dir}/committee-membership-current.json")

	# https://unitedstates.github.io/congress-legislators/committee-membership-current.json
	# https://unitedstates.github.io/congress-legislators/committees-historical.json
	# https://unitedstates.github.io/congress-legislators/legislators-current.json

	return success


def main():
	"""
	Main function to download and process congressional data.
	"""
	print("Starting congressional data download...")
	
	# Create output directory
	output_dir = "./data"
	os.makedirs(output_dir, exist_ok=True)

	# Download unitedstates data.
	if download_unitedstates_data(output_dir):
		print("Data downloaded from unitedstates.github.io successfully.")
	else:
		print("Failed to download data from unitedstates.github.io.")

	# Download voteview data.
	if download_voteview_data(output_dir):
		print("Data downloaded from voteview.com successfully.")
	else:
		print("Failed to download data from voteview.com.")
	
	print("\nData download complete!")
	
	# Exit the program
	exit(0)


if __name__ == "__main__":
	main()
