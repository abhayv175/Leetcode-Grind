"""
Problem:     011. Two Integer Sum II
Difficulty:  Medium
Link:        https://neetcode.io/problems/two-integer-sum-ii/question
Topic:       Two Pointers (2 / 5) | NeetCode 150 (#11 / 150)
Tags:        Array, Two Pointers, Binary Search

Problem Statement:
    Given an array of integers `numbers` that is sorted in non-decreasing order.

    Return the indices (1-indexed) of two numbers, `[index1, index2]`, such that they add up to a given target number `target` and `index1 < index2`. Note that `index1` and `index2` cannot be equal, therefore you may not use the same element twice.

    There will always be exactly one valid solution.

    Your solution must use O(1) additional space.

    Example 1:

    Input: numbers = [1,2,3,4], target = 3

    Output: [1,2]

    Explanation:
    The sum of 1 and 2 is 3. Since we are assuming a 1-indexed array, `index1` = 1, `index2` = 2. We return `[1, 2]`.

    Constraints:
    * `2 <= numbers.length <= 30000`
    * `-1000 <= numbers[i] <= 1000`
    * `-1000 <= target <= 1000`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.twoSum([1, 2, 3, 4], 3) == [1, 2], "Test 1 Failed"
    print("✓ All test cases passed!")
