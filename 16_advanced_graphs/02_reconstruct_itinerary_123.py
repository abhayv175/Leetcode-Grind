"""
Problem:     123. Reconstruct Flight Path
Difficulty:  Hard
Link:        https://neetcode.io/problems/reconstruct-flight-path/question
Topic:       Advanced Graphs (2 / 6) | NeetCode 150 (#123 / 150)
Tags:        Depth-First Search, Graph Theory, Eulerian Circuit

Problem Statement:
    You are given a list of flight tickets `tickets` where `tickets[i] = [from_i, to_i]` represent the source airport and the destination airport.

    Each `from_i` and `to_i` consists of three uppercase English letters.

    Reconstruct the itinerary in order and return it.

    All of the tickets belong to someone who originally departed from `"JFK"`. Your objective is to reconstruct the flight path that this person took, assuming each ticket was used exactly once.

    If there are multiple valid flight paths, return the lexicographically smallest one.
    * For example, the itinerary `["JFK", "SEA"]` has a smaller lexical order than `["JFK", "SFO"]`.

    You may assume all the tickets form at least one valid flight path.

    Example 1:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/e5ea2ea5-da22-4c22-a5c1-5840dab7fb00/public]

    Input: tickets = [["BUF","HOU"],["HOU","SEA"],["JFK","BUF"]]

    Output: ["JFK","BUF","HOU","SEA"]

    Example 2:

    [Image: https://imagedelivery.net/CLfkmk9Wzy8_9HRyug4EVA/9bfece1f-1fec-4618-4f95-31b2abcd3100/public]

    Input: tickets = [["HOU","JFK"],["SEA","JFK"],["JFK","SEA"],["JFK","HOU"]]

    Output: ["JFK","HOU","JFK","SEA","JFK"]

    Explanation: Another possible reconstruction is `["JFK","SEA","JFK","HOU","JFK"]` but it is lexicographically larger.

    Constraints:
    * `1 <= tickets.length <= 300`
    * `from_i != to_i`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.findItinerary([['BUF', 'HOU'], ['HOU', 'SEA'], ['JFK', 'BUF']]) == ['JFK', 'BUF', 'HOU', 'SEA'], "Test 1 Failed"
    assert sol.findItinerary([['HOU', 'JFK'], ['SEA', 'JFK'], ['JFK', 'SEA'], ['JFK', 'HOU']]) == ['JFK', 'HOU', 'JFK', 'SEA', 'JFK'], "Test 2 Failed"
    print("✓ All test cases passed!")
