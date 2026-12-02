"""
Problem:     012. 3Sum
Difficulty:  Medium
Link:        https://neetcode.io/problems/three-integer-sum/question
Topic:       Two Pointers (3 / 5) | NeetCode 150 (#12 / 150)
Tags:        Array, Two Pointers, Sorting

Problem Statement:
    Given an integer array `nums`, return all the triplets `[nums[i], nums[j], nums[k]]` where `nums[i] + nums[j] + nums[k] == 0`, and the indices `i`, `j` and `k` are all distinct.

    The output should *not* contain any duplicate triplets. You may return the output and the triplets in any order.

    Example 1:

    Input: nums = [-1,0,1,2,-1,-4]

    Output: [[-1,-1,2],[-1,0,1]]

    Explanation:
    `nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.`
    `nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.`
    `nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.`
    The distinct triplets are `[-1,0,1]` and `[-1,-1,2]`.

    Example 2:

    Input: nums = [0,1,1]

    Output: []

    Explanation: The only possible triplet does not sum up to 0.

    Example 3:

    Input: nums = [0,0,0]

    Output: [[0,0,0]]

    Explanation: The only possible triplet sums up to 0.

    Constraints:
    * `3 <= nums.length <= 3000`
    * `-10^5 <= nums[i] <= 10^5`

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sorted(sorted(x) for x in sol.threeSum([-1, 0, 1, 2, -1, -4])) == [[-1, -1, 2], [-1, 0, 1]], "Test 1 Failed"
    assert sorted(sorted(x) for x in sol.threeSum([0, 1, 1])) == [], "Test 2 Failed"
    assert sorted(sorted(x) for x in sol.threeSum([0, 0, 0])) == [[0, 0, 0]], "Test 3 Failed"
    print("✓ All test cases passed!")
