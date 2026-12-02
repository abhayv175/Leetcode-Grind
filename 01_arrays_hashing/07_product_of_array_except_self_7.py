"""
Problem:     007. Products of Array Except Self
Difficulty:  Medium
Link:        https://neetcode.io/problems/products-of-array-discluding-self/question
Topic:       Arrays & Hashing (7 / 9) | NeetCode 150 (#7 / 150)
Tags:        Array, Prefix Sum

Problem Statement:
    Given an integer array `nums`, return an array `output` where `output[i]` is the product of all the elements of `nums` except `nums[i]`.

    Each product is guaranteed to fit in a 32-bit integer.

    Follow-up: Could you solve it in O(n) time without using the division operation?

    Example 1:

    Input: nums = [1,2,4,6]

    Output: [48,24,12,8]

    Example 2:

    Input: nums = [-1,0,1,2,3]

    Output: [0,-6,0,0,0]

    Constraints:
    * `2 <= nums.length <= 100,000`
    * `-30 <= nums[i] <= 30`
    * The product of any prefix or suffix of `nums` is guaranteed to fit in a 32-bit integer.

Approach:
    TODO: Document your approach here.

Complexity:
    - Time:  O(?)
    - Space: O(?)
"""

from __future__ import annotations
from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pass


# Local Test Harness
if __name__ == "__main__":
    sol = Solution()
    assert sol.productExceptSelf([1, 2, 4, 6]) == [48, 24, 12, 8], "Test 1 Failed"
    assert sol.productExceptSelf([-1, 0, 1, 2, 3]) == [0, -6, 0, 0, 0], "Test 2 Failed"
    print("✓ All test cases passed!")
