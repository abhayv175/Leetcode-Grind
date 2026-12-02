"""
Problem:     025. Car Fleet
Difficulty:  Medium
Link:        https://neetcode.io/problems/car-fleet/question
Topic:       Stack (5 / 6) | NeetCode 150 (#25 / 150)
Tags:        Array, Stack, Sorting, Monotonic Stack

Problem Statement:
    There are `n` cars traveling to the same destination on a one-lane highway.

    You are given two arrays of integers `position` and `speed`, both of length `n`.
    * `position[i]` is the position of the `ith car` (in miles)
    * `speed[i]` is the speed of the `ith` car (in miles per hour)

    The destination is at position `target` miles.

    A car can not pass another car ahead of it. It can only catch up to another car and then drive at the same speed as the car ahead of it.

    A car fleet is a non-empty set of cars driving at the same position and same speed. A single car is also considered a car fleet.

    If a car catches up to a car fleet the moment the fleet reaches the destination, then the car is considered to be part of the fleet.

    Return the number of different car fleets that will arrive at the destination.

    Example 1:

    Input: target = 10, position = [1,4], speed = [3,2]

    Output: 1

    Explanation: The cars starting at 1 (speed 3) and 4 (speed 2) become a fleet, meeting each other at 10, the destination.

    Example 2:

    Input: target = 10, position = [4,1,0,7], speed = [2,2,1,1]

    Output: 3

    Explanation: The cars starting at 4 and 7 become a fleet at position 10. The cars starting at 1 and 0 never catch up to the car ahead of them. Thus, there are 3 car fleets that will arrive at the destination.

    Constraints:
    * `n == position.length == speed.length`.
    * `1 <= n <= 100,000`
    * `0 < target <= 1,000,000`
    * `1 <= speed[i] <= 1,000,000`
    * `0 <= position[i] < target`
    * All the values of `position` are unique.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.carFleet(10, [1, 4], [3, 2]) == 1, "Test 1 Failed"
    assert sol.carFleet(10, [4, 1, 0, 7], [2, 2, 1, 1]) == 3, "Test 2 Failed"
    print("✓ All test cases passed!")
