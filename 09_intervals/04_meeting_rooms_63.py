"""
Problem:     063. Meeting Rooms
Difficulty:  Easy
Link:        https://neetcode.io/problems/meeting-schedule/question
Topic:       Intervals (4 / 6) | NeetCode 150 (#63 / 150)
Tags:        Array, Sorting

Problem Statement:
    Given an array of meeting time interval objects consisting of start and end times `[[start_1,end_1],[start_2,end_2],...] (start_i < end_i)`, determine if a person could add all meetings to their schedule without any conflicts. The intervals may be provided in any order.

    Note: (0,8),(8,10) is not considered a conflict at 8

    Example 1:

    Input: intervals = [(0,30),(5,10),(15,20)]

    Output: false

    Explanation:
    * `(0,30)` and `(5,10)` will conflict
    * `(0,30)` and `(15,20)` will conflict

    Example 2:

    Input: intervals = [(5,8),(9,15)]

    Output: true

    Constraints:
    * `0 <= intervals.length <= 500`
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
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.canAttendMeetings([Interval(0, 30), Interval(5, 10), Interval(15, 20)]) is False, "Test 1 Failed"
    assert sol.canAttendMeetings([Interval(5, 8), Interval(9, 15)]) is True, "Test 2 Failed"
    print("✓ All test cases passed!")
