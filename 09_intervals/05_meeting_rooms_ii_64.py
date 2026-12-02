"""
Problem:     064. Meeting Rooms II
Difficulty:  Medium
Link:        https://neetcode.io/problems/meeting-schedule-ii/question
Topic:       Intervals (5 / 6) | NeetCode 150 (#64 / 150)
Tags:        Array, Two Pointers, Greedy, Sorting, Heap (Priority Queue), Prefix Sum

Problem Statement:
    Given an array of meeting time interval objects consisting of start and end times `[[start_1,end_1],[start_2,end_2],...] (start_i < end_i)`, find the minimum number of rooms required to schedule all meetings without any conflicts.

    Note: `(0,8),(8,10)` is NOT considered a conflict at 8.

    Example 1:

    Input: intervals = [(0,40),(5,10),(15,20)]

    Output: 2

    Explanation:
    room1: `(0,40)`
    room2: `(5,10),(15,20)`

    Example 2:

    Input: intervals = [(4,9)]

    Output: 1

    Constraints:
    * `0 <= intervals.length <= 100,000`
    * `0 <= intervals[i].start < intervals[i].end <= 1,000,000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


# Definition of Interval:

class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end


class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.minMeetingRooms([Interval(0, 40), Interval(5, 10), Interval(15, 20)]) == 2, "Test 1 Failed"
    assert sol.minMeetingRooms([Interval(4, 9)]) == 1, "Test 2 Failed"
    print("✓ All test cases passed!")
