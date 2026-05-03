"""logic module for voting project"""

import csv
import os
from datetime import datetime
from typing import Tuple


class VotingLogic:
    """handles voting logic & data input+output"""

    DATA_FILE = "votes.csv"

    def __init__(self) -> None:
        """initialize voting logic w/ data file path"""
        pass

    def has_voted(self, voter_id: int) -> bool:
        """checks if voter ID exists in votes.csv"""
        if not os.path.exists(self.DATA_FILE):
            return False
        with open(self.DATA_FILE, 'r') as f:
            for row in csv.reader(f):
                if row and row[0] == str(voter_id):
                    return True
        return False

    def record_vote(self, voter_id: int, candidate: int) -> None:
        """records vote to CSV file"""
        new_file = not os.path.exists(self.DATA_FILE)
        with open(self.DATA_FILE, 'a', newline='') as f:
            writer = csv.writer(f)
            if new_file:
                writer.writerow(['voter_id', 'candidate', 'timestamp'])
            writer.writerow([voter_id, candidate, datetime.now()])

    def get_vote_counts(self) -> dict:
        """return vote counts per candidate"""
        counts = {1: 0, 2: 0, 3: 0}
        if not os.path.exists(self.DATA_FILE):
            return counts

        with open(self.DATA_FILE, 'r') as f:
            reader = csv.reader(f)
            next(reader, None)
            for row in reader:
                if len(row) >= 2:
                    try:
                        cand = int(row[1])
                        if cand in counts:
                            counts[cand] += 1
                    except (ValueError, IndexError):
                        pass
        return counts

    def cast_vote(self, voter_id: int, candidate: int) -> Tuple[bool, str]:
        """vote processing+validation"""
        # validates candidate selection
        if candidate == -1:
            return False, "Select a candidate"

        # check for duplicate votes
        if self.has_voted(voter_id):
            return False, f"ERROR: Voter ID {voter_id} has already voted!"

        # record votes cast
        self.record_vote(voter_id, candidate)

        candidate_names = {1: "Isabella", 2: "Genji", 3: "Hannah"}
        return True, f"Voted successfully for {candidate_names[candidate]}!"